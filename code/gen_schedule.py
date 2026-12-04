#!/usr/bin/env python3
# CC 补充实验 · 随机排列表生成器（Windows 侧，stdlib；不碰集群）
# 用法: C:\Python314\python.exe gen_schedule.py
# 产出: ..\随机排列表.csv（71 行：E1 24 + E2-T3 16 + E2-head 16 + E3 15）
# 冻结方法: random.Random(SEED).shuffle；SEED=20261124。同种子重跑须逐字节复现。
# 时段标签 S1/S2/B1-B3 为计划分组；实际起止时刻以各轮 session.log/run_meta 为准。
import csv, hashlib, os, random

SEED = 20261124
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "随机排列表.csv")
WA, WB = "192.168.2.20", "192.168.2.19"
rng = random.Random(SEED)
rows = []


def add(exp, session, block, pair, seq, run, cond, sup, ip, note=""):
    rows.append([exp, session, block, pair, seq, run, cond, sup, ip, note])


# ---- E1：2 机 x 3 区组 x ABCD，区组内随机；区组分属两个时段 ----
s1 = ["WA-b1", "WB-b1", "WA-b2"]
s2 = ["WB-b2", "WA-b3", "WB-b3"]
rng.shuffle(s1)
rng.shuffle(s2)
for sess, blocks in (("S1", s1), ("S2", s2)):
    for b in blocks:
        conds = ["A", "B", "C", "D"]
        rng.shuffle(conds)
        ip = WA if b.startswith("WA") else WB
        for i, c in enumerate(conds, 1):
            note = "窗末解除限制并单独计时恢复" if c in "CD" else ""
            add("E1", sess, b, "", i, f"E1-{b}-{c}", c, "W", ip, note)

# ---- E2-T3 / E2-head：各 8 对；每机 4 对，S->W / W->S 各 2，顺序随机 ----
for exp, prefix, cond in (("E2-T3", "T3", "T3"), ("E2-head", "HD", "HEAD")):
    pairs = []
    for wk, ip in (("WA", WA), ("WB", WB)):
        orders = ["SW", "WS", "SW", "WS"]
        rng.shuffle(orders)
        for k, od in enumerate(orders, 1):
            pid = f"{prefix}-p{len(pairs) + 1:02d}"
            sess = "S1" if k <= 2 else "S2"
            pairs.append((pid, wk, ip, od, sess))
    for sess in ("S1", "S2"):
        grp = [p for p in pairs if p[4] == sess]
        rng.shuffle(grp)
        for pid, wk, ip, od, _ in grp:
            tag = "E2T3" if exp == "E2-T3" else "E2HD"
            for seq, sup in enumerate(od, 1):
                add(exp, sess, pid, pid, seq, f"{tag}-{pid}-{sup}", cond, sup, ip,
                    f"pair_order={od[0]}->{od[1]}; 两轮间切换方案并重核哈希")

# ---- E3：10/45/170s 各 5 次，15 事件随机轮换，分 3 批 ----
tiers = ["10"] * 5 + ["45"] * 5 + ["170"] * 5
rng.shuffle(tiers)
for i, t in enumerate(tiers, 1):
    add("E3", f"B{(i - 1) // 5 + 1}", f"w{t}", "", i, f"E3-e{i:02d}", t, "W", WA,
        f"nominal_down={t}s; 全池9台worker逐台记录")

# ---- 自检 ----
assert len(rows) == 71
e1 = [r for r in rows if r[0] == "E1"]
assert len(e1) == 24
for b in {r[2] for r in e1}:
    assert sorted(r[6] for r in e1 if r[2] == b) == ["A", "B", "C", "D"]
for exp in ("E2-T3", "E2-head"):
    rs = [r for r in rows if r[0] == exp]
    assert len(rs) == 16
    for wk in ("WA", "WB"):
        ods = [r[9].split("=")[1].split(";")[0] for r in rs if r[2].startswith(("T3", "HD"))
               and r[4] == 1 and ((r[8] == WA) == (wk == "WA"))]
        assert sorted(ods) == ["S->W", "S->W", "W->S", "W->S"], (exp, wk, ods)
e3 = [r for r in rows if r[0] == "E3"]
assert len(e3) == 15
for t in ("10", "45", "170"):
    assert sum(1 for r in e3 if r[6] == t) == 5
assert len({r[5] for r in rows}) == 71  # run_id 全局唯一

with open(OUT, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["experiment", "session", "block_id", "pair_id", "seq_in_block",
                "run_id", "condition", "supervisor", "worker_ip", "notes"])
    w.writerows(rows)
print(f"OK 写入 {OUT}（{len(rows)} 行，SEED={SEED}）")

print("\n== E1 区组执行顺序 ==")
for b in dict.fromkeys(r[2] for r in e1):
    rs = [r for r in e1 if r[2] == b]
    print(f"{rs[0][1]} {b}: " + " ".join(r[6] for r in rs))
print("\n== E2 配对（pair 机位 顺序 时段）==")
for exp, prefix in (("E2-T3", "T3"), ("E2-head", "HD")):
    seen = []
    for r in rows:
        if r[0] == exp and r[4] == 1 and r[3] not in seen:
            seen.append(r[3])
            wk = "WA" if r[8] == WA else "WB"
            print(f"{exp} {r[3]} {wk} {r[9].split(';')[0]} {r[1]}")
print("\n== E3 事件序列 ==")
print(" ".join(f"{r[5]}({r[6]}s,{r[1]})" for r in e3))

print("\n== 脚本/基线unit sha256（冻结记录用）==")
for name in ("worker_sampler.sh", "gcs_poller.py", "run_round.sh", "analyze_round.py",
             "gen_schedule.py", os.path.join("..", "ray-worker-baseline.service")):
    p = os.path.join(HERE, name)
    h = hashlib.sha256(open(p, "rb").read()).hexdigest()
    print(f"{h}  {os.path.basename(name)}")

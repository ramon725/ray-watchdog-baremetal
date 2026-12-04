#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CC 补充实验 · 增量拉回解包/哈希链核验器 unpack_incremental.py（仅 Windows 侧运行）
2026-11-27 提速条款 B/C（冻结记录附录 C）。原始数据零改动：主流(master)只追加，
每轮全量快照 = master 前 offset 字节，sha256 与 002 侧 transfer_manifest.tsv 全量哈希核对。

用法:
  1) 播种（以已双侧核对的 P0 全量快照为前缀起点，一次性）:
     python unpack_incremental.py --seed-from <P0轮目录> <state_dir>
  2) 解包+核验+逐轮判读（正式批）:
     python unpack_incremental.py <tar路径> <out_root> <state_dir> --analyze <analyze_round.py路径>
     流程（逐轮）: 核验/追加 master -> 硬链接全量视图 -> analyze_round.py -> 撤硬链接(只留 .seg)
     -> state.done 标记。analyze 失败即停，修复后手动 analyze 再 --finalize。
  3) 手动收尾（analyze 失败修复后）:
     python unpack_incremental.py --finalize <out_root> <state_dir> <轮目录相对路径>

存储约束: D 盘空间有限，每轮不另存全量副本；master 单份增长，.seg 为传输证据，
manifest+state.json 为哈希链账本。重分析某轮 = 取 master 前 size 字节（哈希可验）。
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sanitize(key):
    return re.sub(r"[^0-9A-Za-z._-]", "_", key)


def master_path(state_dir, key):
    return os.path.join(state_dir, "masters", sanitize(key))


def load_state(state_dir):
    p = os.path.join(state_dir, "state.json")
    if os.path.isfile(p):
        with open(p, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"keys": {}, "done": []}


def save_state(state_dir, state):
    os.makedirs(state_dir, exist_ok=True)
    p = os.path.join(state_dir, "state.json")
    tmp = p + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=1)
    os.replace(tmp, p)


def read_worker_ip(round_dir):
    meta = os.path.join(round_dir, "run_meta.txt")
    if os.path.isfile(meta):
        with open(meta, "r", encoding="utf-8", errors="replace") as f:
            for line in f:
                if line.startswith("worker_ip="):
                    return line.strip().split("=", 1)[1]
    return ""


def key_of(round_dir, rel):
    """rel 用 / 分隔；与 002 侧 pack_incremental.sh key_of 同口径。"""
    wip = read_worker_ip(round_dir)
    if rel == "gcs_events.csv":
        return "192.168.2.11:/tmp/e_gcs_events.csv"
    if rel == "gcs_loop.out":
        return "192.168.2.11:/tmp/e_gcs_loop.out"
    if rel == "worker_events.csv" and wip:
        return wip + ":/tmp/e_worker_events.csv"
    if rel == "ray-watchdog.log" and wip:
        return wip + ":/tmp/ray-watchdog.log"
    m = re.match(r"w(\d+)/(worker_events\.csv|ray-watchdog\.log)$", rel)
    if m:
        suffix = "e_worker_events.csv" if m.group(2) == "worker_events.csv" else "ray-watchdog.log"
        return "192.168.2.%s:/tmp/%s" % (m.group(1), suffix)
    return None


def link_view(master, plain):
    if os.path.exists(plain):
        os.remove(plain)
    try:
        os.link(master, plain)
    except OSError:
        shutil.copyfile(master, plain)
        print("[WARN] 硬链接失败，回退复制（占双份磁盘）: %s" % plain)


def seed(p0_dir, state_dir):
    """以 P0 全量快照播种 master；同源多份（顶层与 w20/）取 mtime 最新。"""
    state = load_state(state_dir)
    cands = {}
    for root, _dirs, files in os.walk(p0_dir):
        for name in files:
            full = os.path.join(root, name)
            rel = os.path.relpath(full, p0_dir).replace(os.sep, "/")
            k = key_of(p0_dir, rel)
            if k:
                cands.setdefault(k, []).append(full)
    os.makedirs(os.path.join(state_dir, "masters"), exist_ok=True)
    for k, paths in sorted(cands.items()):
        src = max(paths, key=os.path.getmtime)
        dst = master_path(state_dir, k)
        shutil.copyfile(src, dst)
        size = os.path.getsize(dst)
        h = sha256_file(dst)
        state["keys"][k] = {"offset": size, "sha256": h, "path": dst}
        print("SEED %s <- %s size=%d sha256=%s" % (k, src, size, h))
    save_state(state_dir, state)
    print("SEED_DONE keys=%d" % len(cands))


def safe_extract(tar, out_root):
    members = []
    for m in tar.getmembers():
        name = m.name
        while name.startswith("./"):
            name = name[2:]
        if not name or name.startswith("/") or ".." in name.replace("\\", "/").split("/"):
            raise SystemExit("拒绝非法 tar 成员: %s" % m.name)
        if not (m.isfile() or m.isdir()):
            raise SystemExit("拒绝非常规 tar 成员: %s" % m.name)
        m.name = name
        members.append(m)
    tar.extractall(out_root, members=members)


def finalize_round(out_root, state_dir, state, round_rel, rows, report):
    rd = os.path.join(out_root, round_rel.replace("/", os.sep))
    for row in rows:
        plain = os.path.join(rd, row["file"].replace("/", os.sep))
        k = row["srckey"]
        mp = state["keys"][k]["path"]
        if os.path.isfile(plain) and os.path.samefile(plain, mp):
            os.remove(plain)
            report.append("FINALIZE %s %s（全量视图已撤，.seg+master 保留）" % (round_rel, row["file"]))
    state["done"].append(round_rel)
    save_state(state_dir, state)


def unpack(tar_path, out_root, state_dir, analyze_py):
    state = load_state(state_dir)
    os.makedirs(out_root, exist_ok=True)
    os.makedirs(os.path.join(state_dir, "masters"), exist_ok=True)
    tar_name = os.path.splitext(os.path.basename(tar_path))[0]
    report = ["UNPACK %s -> %s" % (tar_path, out_root)]
    with tarfile.open(tar_path, "r:*") as tar:
        safe_extract(tar, out_root)
    man_src = os.path.join(out_root, "transfer_manifest.tsv")
    man_dst_dir = os.path.join(out_root, "manifests")
    os.makedirs(man_dst_dir, exist_ok=True)
    man_dst = os.path.join(man_dst_dir, tar_name + ".tsv")
    shutil.copyfile(man_src, man_dst)
    os.remove(man_src)
    groups = {}
    order = []
    with open(man_dst, "r", encoding="utf-8") as f:
        header = f.readline().rstrip("\n").split("\t")
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) != len(header):
                raise SystemExit("manifest 列数不符: %r" % line)
            row = dict(zip(header, p))
            if row["round"] not in groups:
                groups[row["round"]] = []
                order.append(row["round"])
            groups[row["round"]].append(row)
    for round_rel in order:
        rows = groups[round_rel]
        if round_rel in state["done"]:
            print("SKIP 已完成轮: %s" % round_rel)
            continue
        rd = os.path.join(out_root, round_rel.replace("/", os.sep))
        print("== ROUND %s ==" % round_rel)
        for row in rows:
            rel = row["file"]
            k = row["srckey"]
            size = int(row["size"])
            plain = os.path.join(rd, rel.replace("/", os.sep))
            mp = master_path(state_dir, k)
            if row["mode"] == "full":
                if not os.path.isfile(plain):
                    raise SystemExit("FAIL 缺全量文件: %s" % plain)
                if os.path.getsize(plain) != size or sha256_file(plain) != row["full_sha256"]:
                    raise SystemExit("FAIL 全量哈希/字节不符: %s %s" % (round_rel, rel))
                shutil.copyfile(plain, mp)
                os.remove(plain)
                state["keys"][k] = {"offset": size, "sha256": row["full_sha256"], "path": mp}
                link_view(mp, plain)
                report.append("VERIFY OK %s %s mode=full size=%d sha256=%s" % (round_rel, rel, size, row["full_sha256"]))
            elif row["mode"] == "seg":
                st = state["keys"].get(k)
                if st is None:
                    raise SystemExit("FAIL 无前置 master（需 FULL=1 重打包）: %s %s" % (round_rel, rel))
                off = int(row["offset"])
                if st["offset"] != off or st["sha256"] != row["prev_sha256"] or sha256_file(mp) != row["prev_sha256"]:
                    raise SystemExit("FAIL 哈希链断裂（需 FULL=1 重打包）: %s %s" % (round_rel, rel))
                seg = plain + ".seg"
                if not os.path.isfile(seg):
                    raise SystemExit("FAIL 缺增量段: %s" % seg)
                with open(seg, "rb") as f:
                    data = f.read()
                if sha256_file(seg) != row["seg_sha256"]:
                    raise SystemExit("FAIL 段哈希不符: %s" % seg)
                with open(mp, "ab") as f:
                    f.write(data)
                if os.path.getsize(mp) != size or sha256_file(mp) != row["full_sha256"]:
                    raise SystemExit("FAIL 追加后全量哈希/字节不符: %s %s" % (round_rel, rel))
                state["keys"][k] = {"offset": size, "sha256": row["full_sha256"], "path": mp}
                link_view(mp, plain)
                report.append("VERIFY OK %s %s mode=seg offset=%d segbytes=%d sha256=%s" % (round_rel, rel, off, len(data), row["full_sha256"]))
            else:
                raise SystemExit("FAIL 未知 mode: %r" % row["mode"])
            print("  %s %s OK" % (row["mode"], rel))
        save_state(state_dir, state)
        # 逐轮判读（master 此刻恰为该轮快照；判读后立即撤视图，防后续追加污染）
        r = subprocess.run([sys.executable, analyze_py, rd], cwd=out_root)
        report.append("ANALYZE %s rc=%d" % (round_rel, r.returncode))
        if r.returncode != 0:
            with open(os.path.join(out_root, "unpack-verify-%s.txt" % tar_name), "w", encoding="utf-8") as f:
                f.write("\n".join(report) + "\n")
            raise SystemExit("STOP analyze rc=%d round=%s（修复后手动 analyze，再 --finalize）" % (r.returncode, round_rel))
        finalize_round(out_root, state_dir, state, round_rel, rows, report)
        print("== ROUND %s 完成（视图已撤，只留 .seg）==" % round_rel)
    with open(os.path.join(out_root, "unpack-verify-%s.txt" % tar_name), "w", encoding="utf-8") as f:
        f.write("\n".join(report) + "\n")
    print("UNPACK_DONE rounds=%d report=%s" % (len(order), os.path.join(out_root, "unpack-verify-%s.txt" % tar_name)))


def main():
    a = sys.argv[1:]
    if len(a) >= 3 and a[0] == "--seed-from":
        seed(a[1], a[2])
    elif len(a) >= 4 and a[0] == "--finalize":
        out_root, state_dir, round_rel = a[1], a[2], a[3]
        state = load_state(state_dir)
        rows = []
        man_dir = os.path.join(out_root, "manifests")
        for name in sorted(os.listdir(man_dir)):
            with open(os.path.join(man_dir, name), "r", encoding="utf-8") as f:
                header = f.readline().rstrip("\n").split("\t")
                for line in f:
                    p = line.rstrip("\n").split("\t")
                    row = dict(zip(header, p))
                    if row["round"] == round_rel:
                        rows.append(row)
        if not rows:
            raise SystemExit("未找到轮 manifest 行: %s" % round_rel)
        report = []
        finalize_round(out_root, state_dir, state, round_rel, rows, report)
        print("\n".join(report))
        print("FINALIZE_DONE %s" % round_rel)
    elif len(a) == 5 and a[3] == "--analyze":
        unpack(a[0], a[1], a[2], a[4])
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()

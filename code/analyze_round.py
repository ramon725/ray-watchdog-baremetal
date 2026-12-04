#!/usr/bin/env python3
# CC 补充实验 · 离线判读器 analyze_round.py（SOP §2.3/§3.3；Windows 本地跑，stdlib）
# 用法: python analyze_round.py <轮目录>
# 产出: <轮目录>\analysis\{report.md, events.json, main-analyzed.csv}；原始文件零改动。
# 判据（P-0 冻结 2026-11-27）：180 s 入池截止（统一 t0 基准，含 D 组；仅 E3-170 档 240 s）；
# 45 s 稳定窗；流断 >5 s = OBS_MISSING。多化身死亡循环按首见序跟踪最新 NodeID（P0-E1D-01 定案）。
import sys, os, re, json, csv, datetime, bisect

TZ8 = datetime.timezone(datetime.timedelta(hours=8))
ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
MON = {m: i + 1 for i, m in enumerate(
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])}
# watchdog 日志双 locale（CST=+08）；英文 12h 手工转换，不依赖 locale strptime
WD_EN = re.compile(r"\[[A-Za-z]{3} ([A-Za-z]{3}) +(\d{1,2}) (\d{2}):(\d{2}):(\d{2}) (AM|PM) CST (\d{4})\]")
WD_ZH = re.compile(r"\[(\d{4})年 (\d{1,2})月 (\d{1,2})日 \S+ (\d{2}):(\d{2}):(\d{2}) CST\]")
JOURNAL_TS = re.compile(r"^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}[+-]\d{2}:?\d{2}) ")


def wd_epoch(line):
    m = WD_EN.search(line)
    if m:
        mon, d, h, mi, s, ap, y = m.groups()
        h = int(h) % 12 + (12 if ap == "PM" else 0)
        dt = datetime.datetime(int(y), MON[mon], int(d), h, int(mi), int(s), tzinfo=TZ8)
        return dt.timestamp()
    m = WD_ZH.search(line)
    if m:
        y, mo, d, h, mi, s = map(int, m.groups())
        return datetime.datetime(y, mo, d, h, mi, s, tzinfo=TZ8).timestamp()
    return None


def load_marks(rd):
    marks = {}
    with open(os.path.join(rd, "marks.csv"), encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            try:
                marks[row["label"]] = float(row["epoch_ack"] or row["epoch_send"])
            except (ValueError, TypeError):
                pass
    return marks


def load_meta(rd):
    meta = {}
    with open(os.path.join(rd, "run_meta.txt"), encoding="utf-8") as f:
        for line in f:
            if "=" in line:
                k, v = line.rstrip("\n").split("=", 1)
                meta[k] = v
    return meta


def load_worker(path):
    rows = []
    if not os.path.exists(path):
        return rows
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            p = line.rstrip("\n").split(",")
            if len(p) < 6 or p[0] == "epoch":
                continue
            try:
                rows.append({"e": float(p[0]), "pids": set(x for x in p[2].split("|") if x),
                             "rs": int(p[3]), "lc": int(p[4]), "ub": int(p[5])})
            except ValueError:
                continue
    rows.sort(key=lambda r: r["e"])
    return rows


DEC = json.JSONDecoder()


def load_gcs(path):
    rows = []
    if not os.path.exists(path):
        return rows
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            p = line.rstrip("\n").split(",", 4)
            if len(p) < 5 or p[0] == "q_start":
                continue
            try:
                qs, qe = float(p[0]), float(p[1])
            except ValueError:
                continue
            nodes, err = [], None
            if p[3] == "OK" or p[3] == "ZERO":
                try:
                    nodes, idx = DEC.raw_decode(p[4])
                    err = json.loads(p[4][idx:].lstrip(","))
                except (ValueError, json.JSONDecodeError):
                    pass
            rows.append({"qs": qs, "qe": qe, "st": p[3], "nodes": nodes, "err": err})
    rows.sort(key=lambda r: r["qe"])
    return rows


def load_watchdog(path):
    """返回 [(epoch, kind, 原文)]；kind=loop/other（仅带可解析时间戳的行）。"""
    out = []
    if not os.path.exists(path):
        return out
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            line = ANSI.sub("", line.rstrip("\n"))
            e = wd_epoch(line)
            if e is not None:
                out.append((e, "loop" if "loop:" in line else "other", line))
    out.sort(key=lambda x: x[0])
    return out


def load_journal(path, patterns):
    """systemd short-iso 行 → [(epoch, 原文)]，仅保留匹配 patterns 的行。"""
    out = []
    if not os.path.exists(path):
        return out
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            line = ANSI.sub("", line.rstrip("\n"))
            m = JOURNAL_TS.match(line)
            if not m:
                continue
            if any(re.search(p, line) for p in patterns):
                e = datetime.datetime.strptime(m.group(1), "%Y-%m-%dT%H:%M:%S%z").timestamp()
                out.append((e, line))
    out.sort(key=lambda x: x[0])
    return out


def read_txt(rd, name):
    p = os.path.join(rd, name)
    if os.path.exists(p):
        with open(p, encoding="utf-8", errors="replace") as f:
            return f.read().strip()
    return None
def node_at(row, addr, order=None):
    # 同 Addr 可能同时存在旧死节点与新活节点（P-0 实测 .12 即此形态）：优先取 Alive 条目；
    # 无 Alive 条目时按全流首见序取最新化身的死条目——死条目 JSON 顺序任意（P0-E1D-01 实测），
    # matches[-1] 会回退旧死化身产生伪翻转，故必须用 order（NodeID→首见 q_end）。
    matches = [n for n in row["nodes"] if n.get("Addr") == addr]
    for n in matches:
        if n.get("Alive"):
            return n
    if not matches:
        return None
    if order:
        return max(matches, key=lambda n: order.get(n["NodeID"], 0.0))
    return matches[-1]


def ok_rows(grows):
    return [r for r in grows if r["st"] == "OK"]


def stream_gaps(times, lo, hi, thr=5.0):
    """流自身断：相邻采样间隔 >thr 记段（status 失败是信号，不算断）。"""
    ts = [t for t in times if lo <= t <= hi]
    segs = []
    for a, b in zip(ts, ts[1:]):
        if b - a > thr:
            segs.append({"from": a, "to": b, "gap": round(b - a, 3)})
    return segs


def fmt(e):
    if e is None or e == "":
        return ""
    return datetime.datetime.fromtimestamp(float(e), TZ8).strftime("%H:%M:%S.%f")[:-3]


def analyze(rd):
    meta = load_meta(rd)
    marks = load_marks(rd)
    exp, cond, sup = meta["experiment"], meta["condition"], meta["supervisor"]
    addr = meta["worker_ip"]
    t0 = marks.get(meta.get("t0_label", "inject_ack_remote"))
    if t0 is None:
        raise SystemExit("marks 中无 t0 戳（%s）——轮次可能未注入即中止" % meta.get("t0_label"))
    base = marks.get("release_ack_remote", t0) if cond == "D" else t0
    wend = marks.get("obs_done", t0 + 600)
    # E3 收卷无根 worker 流：全池 9 台在 w<末段>/ 子目录（run_round.sh 收卷段）
    wsub = "w" + addr.rsplit(".", 1)[-1] if exp == "E3" else ""
    wrows = load_worker(os.path.join(rd, wsub, "worker_events.csv"))
    grows = load_gcs(os.path.join(rd, "gcs_events.csv"))
    wd = load_watchdog(os.path.join(rd, wsub, "ray-watchdog.log"))
    oks = ok_rows(grows)
    ok_qe = [r["qe"] for r in oks]
    # 该 Addr 各 NodeID 的全流首见时刻（多化身死亡循环时用于取最新化身）
    nid_order = {}
    for r in oks:
        for n in r["nodes"]:
            if n.get("Addr") == addr:
                nid_order.setdefault(n["NodeID"], r["qe"])
    res = {"t0": t0, "base": base, "window_end": wend, "flags": [], "addr": addr,
           "nid_order": nid_order}

    # 注入前基线：PID 集与旧 NodeID
    pre_w = [r for r in wrows if r["e"] < t0]
    pre_pids = pre_w[-1]["pids"] if pre_w else set()
    pr = read_txt(rd, "pre_raylet.txt")
    if pr:
        pre_pids |= set(x for x in pr.split("|") if x.strip())
    pre_lc = pre_w[-1]["lc"] if pre_w else 0
    old_nid = None
    for r in oks:
        if r["qe"] >= t0:
            break
        n = node_at(r, addr, nid_order)
        if n:
            old_nid = n["NodeID"]
    res["old_node_id"] = old_nid
    res["pre_pids"] = sorted(pre_pids)

    # t_detect：W=watchdog loop 行（sampler lc 跳变交叉佐证）；S=systemd journal
    td, td_src, td_cross = None, "", None
    if sup == "S":
        j = load_journal(os.path.join(rd, "journal_baseline.txt"),
                         [r"Main process exited", r"Scheduled restart"])
        hit = next(((e, l) for e, l in j if e > t0), None)
        if hit:
            td, td_src = hit[0], "journal_baseline: " + hit[1]
    else:
        hit = next(((e, l) for e, k, l in wd if k == "loop" and e > t0), None)
        if hit:
            td, td_src = hit[0], "watchdog loop: " + hit[1]
        cross = next((r["e"] for r in wrows if r["e"] > t0 and r["lc"] > pre_lc), None)
        td_cross = cross
    res["t_detect"], res["t_detect_src"], res["t_detect_cross"] = td, td_src, td_cross

    # t_proc：t0 后首现新 raylet PID
    tp, new_pids = None, set()
    for r in wrows:
        if r["e"] > t0 and r["pids"] - pre_pids:
            tp, new_pids = r["e"], r["pids"] - pre_pids
            break
    res["t_proc"], res["new_pids"] = tp, sorted(new_pids)

    # t_join：t0 后首条 OK 且新 NodeID Alive（首个化身入池，按 Addr 对齐，q_end 计）；
    # new_node_id 在稳定判定段回填为稳定化身（无稳定窗则取截止内末化身）
    tj, first_nid = None, None
    for r in oks:
        if r["qe"] <= t0:
            continue
        n = node_at(r, addr, nid_order)
        if n and n["Alive"] and n["NodeID"] != old_nid:
            tj, first_nid = r["qe"], n["NodeID"]
            break
    res["t_join"], res["first_join_node_id"] = tj, first_nid

    # C 场景成立性：仅 policy 不 restart，窗内无判死且无新 NodeID = 零效应（P0-E1C-01 定案口径）
    if cond == "C" and old_nid is not None and first_nid is None:
        death = next((r for r in oks if t0 < r["qe"] <= wend
                      and not (node_at(r, addr, nid_order) or {}).get("Alive")), None)
        if death is None:
            res["flags"].append("SCENARIO_NOT_REALIZED: C 窗内无判死且无新 NodeID"
                                "（policy 不切断已建连接，零效应）")

    # head 健康口径 + 会话判据
    # E2-head 的 t0=inject_ack（restart 已完成），停机段在 t0 之前——从 inject 远程戳起扫；
    # E3 的 t0=stop_ack，停机段在 t0 之后，口径不变（P0-E2HEAD-01 修复）
    head_base = marks.get("inject_remote", t0) if exp == "E2-head" else t0
    thd = thr_ = None
    for r in grows:
        if r["qe"] > head_base and r["st"] in ("TIMEOUT", "UNREACHABLE"):
            thd = r["qe"]
            break
    if thd is not None:
        thr_ = next((r["qe"] for r in oks if r["qe"] > thd), None)
    res["t_head_down"], res["t_head_ready"] = thd, thr_
    pre_s, post_s = read_txt(rd, "pre_head_session.txt"), read_txt(rd, "post_head_session.txt")
    if exp == "E2-head" and pre_s and post_s and pre_s == post_s:
        res["flags"].append("SCENARIO_NOT_REALIZED: head 会话未变 %s" % pre_s)

    # 流断检测（观察窗内）；E3/E2-head 的 gcs 断若整段落在 [t_head_down,t_head_ready]
    # = head 预期停机（poller 阻塞在 ray.init 重连），非观测缺失（P0-E3-01 定案）
    gaps_w = stream_gaps([r["e"] for r in wrows], t0, wend)
    gaps_g_all = stream_gaps([r["qs"] for r in grows], t0, wend)

    def expected(g):
        return (exp in ("E3", "E2-head") and thd is not None and thr_ is not None
                and g["from"] >= thd and g["to"] <= thr_ + 0.001)

    gaps_g = [g for g in gaps_g_all if not expected(g)]
    res["gaps_worker"], res["gaps_gcs"] = gaps_w, gaps_g
    res["gaps_gcs_expected"] = [g for g in gaps_g_all if expected(g)]
    if gaps_w or gaps_g:
        res["flags"].append("OBS_MISSING: 观察窗内流断 >5s（worker %d 段 / gcs %d 段）"
                            % (len(gaps_w), len(gaps_g)))

    # 入池截止：统一 t0+180 s；仅 E3-170 档放宽至 240 s（P-0 参数确认 2026-11-27：
    # 实测回池 175–176 s 距 180 s 余量仅 ~4 s，用户决策放宽该档）
    cutoff = 240 if exp == "E3" and cond == "170" else 180
    res["cutoff"] = cutoff

    # E3 专属：GCS 不可用双口径 + 全池回池表（9 台 w<末段>/）
    res["gcs_unavailable"], res["pool_rejoin"] = None, []
    if exp == "E3":
        pre_ok = [r for r in oks if r["qe"] <= t0]
        post_ok = [r for r in oks if r["qe"] > t0]
        last_pre = pre_ok[-1]["qe"] if pre_ok else None
        first_post = post_ok[0]["qe"] if post_ok else None
        stop_a, start_a = marks.get("stop_ack_remote"), marks.get("start_ack_remote")
        res["gcs_unavailable"] = {
            "nominal_down_s": float(cond),
            "stop_to_start_s": round(start_a - stop_a, 3) if stop_a and start_a else None,
            "ok_hole_s": round(first_post - last_pre, 3) if last_pre and first_post else None,
            "ok_hole_from": last_pre, "ok_hole_to": first_post,
            "stream_gap_s": round(sum(g["gap"] for g in gaps_g_all), 3),
            "t_head_down_dt0": round(thd - t0, 3) if thd else None,
            "t_head_ready_dt0": round(thr_ - t0, 3) if thr_ else None}
        for i in range(12, 21):
            a = "192.168.2.%d" % i
            old = None
            for r in pre_ok:
                n = node_at(r, a)
                if n:
                    old = n["NodeID"]
            join = new = None
            for r in post_ok:
                n = node_at(r, a)
                if n and n["Alive"] and n["NodeID"] != old:
                    join, new = r["qe"], n["NodeID"]
                    break
            sub = os.path.join(rd, "w%d" % i)
            wr = load_worker(os.path.join(sub, "worker_events.csv"))
            wdl = load_watchdog(os.path.join(sub, "ray-watchdog.log"))
            prew = [r for r in wr if r["e"] < t0]
            pp = prew[-1]["pids"] if prew else set()
            tp_i = next((r["e"] for r in wr if r["e"] > t0 and r["pids"] - pp), None)
            td_i = next((e for e, k, l in wdl if k == "loop" and e > t0), None)
            res["pool_rejoin"].append({
                "addr": a, "old_node_id": old, "new_node_id": new, "t_join": join,
                "dt0": round(join - t0, 3) if join else None,
                "within_cutoff": join is not None and join <= t0 + cutoff,
                "t_detect_wd": td_i, "t_proc_newpid": tp_i})

    # t_stable：45 s 稳定窗完成时刻（窗起点=末次判死后首个存活候选读数，逐候选自然成立）；
    # 候选截止统一 t0+cutoff（180 s，仅 E3-170 档 240 s；含 D 组，不再从 release 起算）；
    # 多化身逐读数跟踪：不锁定首个新 NodeID（P0-E1D-01 缺陷修复）；A/C 无新 NodeID 按旧 NodeID 判
    no_rejoin = first_nid is None and cond in ("A", "C")
    res["no_rejoin"] = no_rejoin

    def cand_nid(r):
        n = node_at(r, addr, nid_order)
        if not (n and n["Alive"]):
            return None
        if no_rejoin:
            return n["NodeID"] if n["NodeID"] == old_nid else None
        return n["NodeID"] if n["NodeID"] != old_nid else None

    ts, confirm, stab_info, stable_nid, last_nid = None, None, None, None, None
    cands = [r for r in oks if t0 < r["qe"] <= t0 + cutoff and cand_nid(r)]
    for c in cands:
        nid = cand_nid(c)
        last_nid = nid
        a, b = c["qe"], c["qe"] + 45
        win_ok = [r for r in oks if a <= r["qe"] <= b]
        good = all(cand_nid(r) == nid for r in win_ok)
        wwin = [r for r in wrows if a <= r["e"] <= b]
        lc_ok = (not wwin) or (wwin[-1]["lc"] == wwin[0]["lc"])
        pid_ok = (not wwin) or all(r["pids"] == wwin[0]["pids"] for r in wwin)
        gw = stream_gaps([r["e"] for r in wrows], a, b)
        gg = [g for g in stream_gaps([r["qs"] for r in grows], a, b) if not expected(g)]
        max_gap = max([g["gap"] for g in gw + gg] + [0.0])
        if good and lc_ok and pid_ok and not gw and not gg and len(win_ok) >= 30:
            ts, confirm = b, b
            stab_info = {"n_readings": len(win_ok), "max_gap": max_gap,
                         "window_start": a, "confirm_at": b, "node_id": nid}
            stable_nid = nid
            break
    if ts is None:
        if not cands:
            res["flags"].append("TIMEOUT: t0+%ds 内无入池候选读数" % cutoff)
        else:
            res["flags"].append("NO_STABLE_WINDOW: 有候选但无连续 45s 稳定窗")
    res["new_node_id"] = stable_nid or last_nid or first_nid
    res["t_stable"], res["t_stable_confirm"], res["stable_info"] = ts, confirm, stab_info
    return meta, marks, res, wrows, grows, oks, ok_qe, wd
def chain_events(res, wrows, oks, wd):
    """E1 机制链：alive 翻转 / loop 行 / UFW BLOCK 增量 / PID 退出出现。"""
    addr = res["addr"]
    t0, wend = res["t0"], res["window_end"]
    ev = []
    prev = None
    for r in oks:
        if not (t0 - 30 <= r["qe"] <= wend):
            continue
        n = node_at(r, addr, res.get("nid_order"))
        st = (bool(n and n["Alive"]), n["NodeID"] if n else None)
        if prev is not None and st != prev:
            ev.append({"t": r["qe"], "src": "gcs", "type": "alive_flip",
                       "detail": "%s -> %s" % (prev, st)})
        prev = st
    for e, k, line in wd:
        if k == "loop" and t0 <= e <= wend:
            ev.append({"t": e, "src": "watchdog", "type": "loop", "detail": line})
    pw = None
    for r in wrows:
        if not (t0 - 30 <= r["e"] <= wend):
            continue
        if pw is not None:
            if r["ub"] > pw["ub"]:
                ev.append({"t": r["e"], "src": "sampler", "type": "ufw_block",
                           "detail": "+%d (cum %d)" % (r["ub"] - pw["ub"], r["ub"])})
            gone, born = pw["pids"] - r["pids"], r["pids"] - pw["pids"]
            if gone:
                ev.append({"t": r["e"], "src": "sampler", "type": "pid_exit", "detail": sorted(gone)})
            if born:
                ev.append({"t": r["e"], "src": "sampler", "type": "pid_new", "detail": sorted(born)})
        pw = r
    ev.sort(key=lambda x: x["t"])
    return ev


def find_episodes(res, oks):
    """新 NodeID 短暂 Alive 区间：ep_end=末次 alive 后首个 dead/absent OK 读数。"""
    addr, t0, wend = res["addr"], res["t0"], res["window_end"]
    old = res["old_node_id"]
    eps, cur = [], None
    for r in oks:
        if r["qe"] <= t0 or r["qe"] > wend:
            continue
        n = node_at(r, addr, res.get("nid_order"))
        nid = n["NodeID"] if (n and n["Alive"] and n["NodeID"] != old) else None
        if nid is not None:
            if cur and cur["nid"] == nid:
                cur["last_alive"] = r["qe"]
            else:
                if cur:
                    cur["end"] = r["qe"]
                    eps.append(cur)
                cur = {"nid": nid, "start": r["qe"], "last_alive": r["qe"], "end": None}
        elif cur:
            cur["end"] = r["qe"]
            eps.append(cur)
            cur = None
    if cur:
        eps.append(cur)
    ts = res.get("t_stable")
    out = []
    for i, ep in enumerate(eps):
        ep["cycle"] = i + 1  # 逐循环编号（协议 §5：同一故障事件内部记录，不当重复试验）
        ep["alive_span"] = round(ep["last_alive"] - ep["start"], 3)
        stable_ep = (ts is not None and ep["nid"] == (res["old_node_id"] if res["no_rejoin"]
                     else res["new_node_id"]) and ep["start"] <= ts <= ep["last_alive"])
        ep["is_stable_episode"] = stable_ep
        if not stable_ep:
            out.append(ep)
    return eps, out


def sampling_miss(res, oks, ok_qe, brief_eps):
    """离线模拟 1/5/15 s 采样 × 相位 × 两规则（候选，P-0 冻结）。
    采样取 q_end<=采样时刻的最近 OK 读数；检出=窗内既见升又见降。"""
    t0, wend = res["t0"], res["window_end"]
    addr = res["addr"]
    summary = {}
    per_event = []
    for ep in brief_eps:
        s = ep["start"]
        e = ep["end"] if ep["end"] is not None else ep["last_alive"]
        rec = {"nid": ep["nid"], "start": s, "end": ep["end"], "alive_span": ep["alive_span"],
               "rules": {}}
        for rule in ("online_only", "nodeid_continuity"):
            det = {}
            for P in (1, 5, 15):
                hits = 0
                for phase in range(P):
                    seen_up = seen_down = False
                    t = t0 + phase
                    lo, hi = s - P, e + P
                    while t <= wend:
                        if lo <= t <= hi:
                            i = bisect.bisect_right(ok_qe, t) - 1
                            if i >= 0:
                                n = node_at(oks[i], addr, res.get("nid_order"))
                                if rule == "online_only":
                                    up = bool(n and n["Alive"])
                                else:
                                    up = bool(n and n["Alive"] and n["NodeID"] == ep["nid"])
                                seen_up |= up
                                seen_down |= not up
                        t += P
                    hits += 1 if (seen_up and seen_down) else 0
                det[str(P)] = {"detect_phases": hits, "n_phases": P,
                               "miss_rate": round(1 - hits / P, 4)}
            rec["rules"][rule] = det
        per_event.append(rec)
    for rule in ("online_only", "nodeid_continuity"):
        summary[rule] = {}
        for P in ("1", "5", "15"):
            rates = [r["rules"][rule][P]["miss_rate"] for r in per_event]
            summary[rule][P] = {"n_events": len(rates),
                                "overall_miss_rate": round(sum(rates) / len(rates), 4) if rates else None}
    return {"definition": "候选，P-0 冻结；事件=新 NodeID 短暂 Alive 区间（未达 45s 稳定）；"
                          "检出=采样窗内既见升又见降；总体=逐事件漏判率均值",
            "per_event": per_event, "summary": summary}
UNIT_SHA = "11b7475dea4dd9c46a634233f2508e28211f4d0d5180024a75e7e7bc42bb2162"
BASE_SHA = "e01af789a0bfea1a5e56446ce002befd8b9fea15a480bc2e067ef5f7d90e230d"
FT = {"A": "none", "B": "service_restart", "C": "policy_restrict", "D": "policy_plus_restart",
      "T3": "process_kill", "HEAD": "head_restart", "10": "head_stop_start",
      "45": "head_stop_start", "170": "head_stop_start"}
FIELDS = ["run_id", "block_id", "experiment", "condition", "supervisor", "host_id",
          "fault_type", "order", "config_hash", "t0", "t_detect", "t_proc", "t_join",
          "t_stable", "t_head_down", "t_head_ready", "old_node_id", "new_node_id",
          "outcome", "timeout", "manual_action", "evidence_pointer"]


def outcome_of(meta, res):
    if meta.get("aborted") == "1":
        return "ABORTED"
    for f in res["flags"]:
        if f.startswith("SCENARIO_NOT_REALIZED"):
            return "SCENARIO_NOT_REALIZED"
    for f in res["flags"]:
        if f.startswith("OBS_MISSING"):
            return "OBS_MISSING"
    if res["t_stable"] is not None:
        return "SUCCESS_STABLE"
    for f in res["flags"]:
        if f.startswith("TIMEOUT"):
            return "TIMEOUT"
    return "NO_STABLE_WINDOW"


def main():
    if len(sys.argv) != 2:
        raise SystemExit("用法: python analyze_round.py <轮目录>")
    rd = os.path.abspath(sys.argv[1])
    meta, marks, res, wrows, grows, oks, ok_qe, wd = analyze(rd)
    chain = chain_events(res, wrows, oks, wd)
    all_eps, brief_eps = find_episodes(res, oks)
    miss = sampling_miss(res, oks, ok_qe, brief_eps)
    outcome = outcome_of(meta, res)
    out = os.path.join(rd, "analysis")
    os.makedirs(out, exist_ok=True)

    row = {"run_id": meta["run_id"], "block_id": meta["block_id"],
           "experiment": meta["experiment"], "condition": meta["condition"],
           "supervisor": meta["supervisor"], "host_id": meta["worker_ip"],
           "fault_type": FT[meta["condition"]], "order": "",
           "config_hash": {"W": UNIT_SHA, "S": BASE_SHA}.get(meta["supervisor"], "NA"),
           "t0": res["t0"], "t_detect": res["t_detect"], "t_proc": res["t_proc"],
           "t_join": res["t_join"], "t_stable": res["t_stable"],
           "t_head_down": res["t_head_down"], "t_head_ready": res["t_head_ready"],
           "old_node_id": res["old_node_id"], "new_node_id": res["new_node_id"],
           "outcome": outcome, "timeout": res["cutoff"],
           "manual_action": "ctrl_c" if meta.get("aborted") == "1" else "none",
           "evidence_pointer": rd}
    with open(os.path.join(out, "main-analyzed.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerow({k: ("" if v is None else v) for k, v in row.items()})

    with open(os.path.join(out, "events.json"), "w", encoding="utf-8") as f:
        json.dump({"meta": meta, "marks": marks, "result": res, "chain": chain,
                   "episodes_all": all_eps, "sampling_miss": miss}, f,
                  ensure_ascii=False, indent=1, default=str)

    t0 = res["t0"]
    dt = lambda k: ("" if res[k] is None else "%.3f" % (res[k] - t0))
    lines = ["# 轮次判读 %s（%s/%s，%s 组，%s）" % (meta["run_id"], meta["experiment"],
             meta["condition"], meta["supervisor"], meta["worker_ip"]),
             "", "- 结局: **%s**" % outcome, "- t0 = %.6f（%s，来源 %s）" % (t0, fmt(t0), meta.get("t0_label")),
             "- 判据: %d s 截止（统一 t0 基准，含 D 组）/ 45 s 稳定窗 / 流断 >5 s = OBS_MISSING（P-0 冻结 2026-11-27）" % res["cutoff"], ""]
    if res["flags"]:
        lines += ["## 标记"] + ["- " + f for f in res["flags"]] + [""]
    lines += ["## 时间口径（相对 t0，秒；空=未观测到）", "",
              "| 字段 | 绝对时刻(CST) | Δt0 (s) |", "|---|---|---|"]
    for k in ("t_detect", "t_proc", "t_join", "t_stable", "t_head_down", "t_head_ready"):
        lines.append("| %s | %s | %s |" % (k, fmt(res[k]), dt(k)))
    lines += ["", "- t_detect 来源: %s" % (res["t_detect_src"] or "无"),
              "- t_detect 交叉佐证（sampler lc 跳变）: %s" % fmt(res["t_detect_cross"]),
              "- t_stable（稳定窗完成时刻）: %s；窗起点 %s；窗内读数 %s" % (
                  fmt(res["t_stable_confirm"]),
                  fmt(res["stable_info"]["window_start"]) if res["stable_info"] else "-",
                  res["stable_info"]["n_readings"] if res["stable_info"] else "-"),
              "- old_node_id: %s" % res["old_node_id"],
              "- new_node_id（稳定/末化身）: %s%s；首个入池化身: %s（t_join）" % (
                  res["new_node_id"], "（NO_REJOIN，按旧 NodeID 判）" if res["no_rejoin"] else "",
                  res.get("first_join_node_id")),
              "- 新 PID: %s；注入前 PID: %s" % (res["new_pids"], res["pre_pids"]), ""]
    lines += ["## 流完整性", "- worker 流断段: %d；gcs 流断段: %d" % (
        len(res["gaps_worker"]), len(res["gaps_gcs"]))]
    for g in res["gaps_worker"] + res["gaps_gcs"]:
        lines.append("  - %s → %s（%.3f s）" % (fmt(g["from"]), fmt(g["to"]), g["gap"]))
    for g in res.get("gaps_gcs_expected", []):
        lines.append("  - [预期停机] %s → %s（%.3f s，head 停机窗内 poller 阻塞 ray.init，非缺失）"
                     % (fmt(g["from"]), fmt(g["to"]), g["gap"]))
    if res["gcs_unavailable"]:
        u = res["gcs_unavailable"]
        lines += ["", "## E3 GCS 不可用时长（双口径）", "",
                  "- 名义停机 %s s；实际 stop_ack→start_ack %s s" % (
                      u["nominal_down_s"], u["stop_to_start_s"]),
                  "- 口径A OK 覆盖空洞: %s s（停机前末 OK %s → 恢复后首 OK %s）" % (
                      u["ok_hole_s"], fmt(u["ok_hole_from"]), fmt(u["ok_hole_to"])),
                  "- 口径B poller 流断合计: %s s（ray.init 阻塞段无行）" % u["stream_gap_s"],
                  "- t_head_down = +%s s；t_head_ready = +%s s" % (
                      u["t_head_down_dt0"], u["t_head_ready_dt0"])]
    if res["pool_rejoin"]:
        lines += ["", "## E3 全池回池表（9 台，截止 t0+%d s）" % res["cutoff"], "",
                  "| worker | 回池 Δt0 (s) | <%d | watchdog 判决 Δt0 | 新 raylet Δt0 | 新 NodeID |" % res["cutoff"],
                  "|---|---|---|---|---|---|"]
        for p in res["pool_rejoin"]:
            d = lambda t: "" if t is None else "%.3f" % (t - t0)
            lines.append("| %s | %s | %s | %s | %s | %s |" % (
                p["addr"], p["dt0"] if p["dt0"] is not None else "未回池",
                "是" if p["within_cutoff"] else "否", d(p["t_detect_wd"]), d(p["t_proc_newpid"]),
                (p["new_node_id"] or "")[:8]))
    lines += ["", "## 机制链事件（%d 条，详见 events.json）" % len(chain)]
    for ev in chain[:40]:
        lines.append("- %s [%s/%s] %s" % (fmt(ev["t"]), ev["src"], ev["type"], ev["detail"]))
    if len(chain) > 40:
        lines.append("- …（其余 %d 条见 events.json）" % (len(chain) - 40))
    lines += ["", "## 入池化身轨迹（逐循环编号，协议 §5；共 %d 个化身）" % len(all_eps), ""]
    if all_eps:
        lines += ["| 循环 | NodeID | 入池 | 判死时刻 | 存活时长(s) | 稳定化身 |", "|---|---|---|---|---|---|"]
        for ep in all_eps:
            lines.append("| %d | %s | %s | %s | %.3f | %s |" % (
                ep["cycle"], ep["nid"][:8], fmt(ep["start"]),
                fmt(ep["end"]) if ep["end"] is not None else "未判死（末 alive %s）" % fmt(ep["last_alive"]),
                ep["alive_span"], "是" if ep["is_stable_episode"] else "否"))
    else:
        lines.append("（窗内无新 NodeID 入池事件）")
    lines += ["", "## 采样漏判模拟（候选，P-0 冻结；短暂入池事件 %d 个）" % len(brief_eps), "",
              "| 规则 | 1 s | 5 s | 15 s |", "|---|---|---|"]
    for rule in ("online_only", "nodeid_continuity"):
        s = miss["summary"][rule]
        lines.append("| %s | %s | %s | %s |" % (rule,
                     *[("—" if s[p]["overall_miss_rate"] is None else "%.1f%%" % (100 * s[p]["overall_miss_rate"]))
                       for p in ("1", "5", "15")]))
    lines += ["", "> 原始文件零改动；本目录全部为派生产物。order 字段留空，合并主 CSV 时回填。"]
    with open(os.path.join(out, "report.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("结局=%s；产物: %s" % (outcome, out))


if __name__ == "__main__":
    main()
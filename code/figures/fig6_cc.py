# -*- coding: utf-8 -*-
"""Figure 6: E1 frozen-protocol replication (24 windows).
Data source: 正式数据/E1/*/*/analysis/report.md (derived products of raw streams;
raw files untouched). Panel (a): per-window t_stable by condition.
Panel (b): sampling miss-rate simulation, 6 D windows x {R1 online-only, R2 NodeID continuity}.
Output: 工作底稿/figure6_cc_replication.pdf (upload dir synced at finalization).
"""
import os, glob, re
import figcommon as fc
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", ".."))
E1 = os.path.join(REPO, "data", "E1")

reports = sorted(glob.glob(os.path.join(E1, "*", "*", "analysis", "report.md")))
assert len(reports) == 24, f"expect 24 reports, got {len(reports)}"

stable = {c: [] for c in "ABCD"}
miss = {"online_only": [], "nodeid_continuity": []}
for rp in reports:
    cond = os.path.basename(os.path.dirname(os.path.dirname(rp))).rsplit("-", 1)[1]
    txt = open(rp, encoding="utf-8").read()
    m = re.search(r"^\| t_stable \|[^|]*\| ([0-9.]+) \|", txt, re.M)
    assert m, rp
    stable[cond].append(float(m.group(1)))
    if cond == "D":
        for rule in miss:
            m2 = re.search(r"^\| " + rule + r" \| ([0-9.]+)% \| ([0-9.]+)% \| ([0-9.]+)% \|", txt, re.M)
            assert m2, (rp, rule)
            miss[rule].append([float(m2.group(i)) for i in (1, 2, 3)])

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16.6 * fc.CM, 5.6 * fc.CM))

# (a) per-window t_stable by condition
labels = ["A\nsham", "B\nrestart", "C\nrule\nremoval", "D\nremoval\n+restart"]
jitter = [-0.16, -0.10, -0.03, 0.03, 0.10, 0.16]
for i, c in enumerate("ABCD"):
    vals = sorted(stable[c])
    xs = [i + 1 + j for j in jitter]
    color = fc.PINK if c == "C" else fc.BLUE
    ax1.scatter(xs, vals, s=14, color=color, zorder=3,
                marker="x" if c == "C" else "o", linewidths=1.0)
    mean = sum(vals) / len(vals)
    ax1.hlines(mean, i + 0.68, i + 1.32, color="0.3", linewidth=0.9, zorder=2)
ax1.axhline(180, color=fc.ORANGE, linestyle="--", linewidth=0.9)
ax1.text(4.42, 180, "180 s deadline", ha="right", va="bottom", fontsize=7, color=fc.ORANGE)
ax1.set_xticks([1, 2, 3, 4]); ax1.set_xticklabels(labels)
ax1.set_xlim(0.5, 4.5); ax1.set_ylim(0, 195)
ax1.set_ylabel(r"$t_{\mathrm{stable}}$ since $t_0$ (s)")
ax1.set_title("(a) Stability-window completion, 24 windows", loc="left")
ax1.text(3, 170, "6/6 scenario\nnot realized", ha="center", va="top", fontsize=7, color=fc.PINK)

# (b) miss-rate vs sampling interval, one line per D window
xs = [1, 5, 15]
for vals in miss["online_only"]:
    ax2.plot(xs, vals, color=fc.ORANGE, alpha=0.55, linewidth=0.9, marker="o", markersize=3)
for vals in miss["nodeid_continuity"]:
    ax2.plot(xs, vals, color=fc.GREEN, alpha=0.55, linewidth=0.9, marker="s", markersize=3)
ax2.plot([], [], color=fc.ORANGE, marker="o", markersize=3, label="R1: online status only")
ax2.plot([], [], color=fc.GREEN, marker="s", markersize=3, label="R2: NodeID continuity")
ax2.set_xscale("log"); ax2.set_xticks(xs); ax2.set_xticklabels(["1", "5", "15"])
ax2.set_xlim(0.8, 19); ax2.set_ylim(-3, 50)
ax2.set_xlabel("Simulated sampling interval (s)")
ax2.set_ylabel("Missed unstable join events (%)")
ax2.set_title("(b) Blind-zone simulation, 6 failure-loop windows", loc="left")
ax2.legend(frameon=False, loc="upper left")

fig.tight_layout(pad=0.6)
out = os.path.join(REPO, "figures", "out", "figure6_cc_replication.pdf")
os.makedirs(os.path.dirname(out), exist_ok=True)
fig.savefig(out, bbox_inches="tight", pad_inches=0.02)
plt.close(fig)
print("figure6_cc_replication.pdf ->", out, os.path.getsize(out), "bytes")
for c in "ABCD":
    v = stable[c]
    print(c, "n=%d mean=%.3f min=%.3f max=%.3f" % (len(v), sum(v) / len(v), min(v), max(v)))
print("R1@15s:", [v[2] for v in miss["online_only"]])
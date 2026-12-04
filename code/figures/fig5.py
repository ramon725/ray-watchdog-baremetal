# -*- coding: utf-8 -*-
"""Figure 5: T3 per-trial time to observed raylet return (process-level)."""
import csv
from figcommon import plt, CM, CSV, BLUE, GREEN, save
from matplotlib.lines import Line2D

rows = list(csv.DictReader(open(CSV, newline="", encoding="utf-8")))
rows = [r for r in rows if r["result"].strip().upper() == "SUCCESS"]
x = [int(r["trial_id"]) for r in rows]
tr = [float(r["t_rejoin_total_s"]) for r in rows]
witness = [r["note"].split("=")[1] for r in rows]
mean = sum(tr) / len(tr)
print("rejoin mean =", round(mean, 2))

fig, ax = plt.subplots(figsize=(8.5 * CM, 7.6 * CM))
fig.subplots_adjust(left=0.17, right=0.97, top=0.97, bottom=0.34)
ax.axhline(mean, color=GREEN, ls=":", lw=1.1, zorder=1)
ax.scatter(x, tr, s=22, color=BLUE, zorder=3, edgecolor="white", linewidth=0.4)
for xi, yi, w in zip(x, tr, witness):
    off = (-13, 4) if xi == 10 else (4, 4)
    ax.annotate(w, (xi, yi), textcoords="offset points", xytext=off,
                fontsize=8, color="0.35")
ax.set_xlim(0.4, 10.6); ax.set_ylim(0, 20)
ax.set_xticks(x)
ax.set_ylabel("time to observed raylet return (s)")
ax.set_xlabel("trial id")
handles = [
    Line2D([], [], color=GREEN, ls=":", lw=1.1, label="mean 12.2 s"),
    Line2D([], [], ls="none", label="beside points: GCS witness node count"),
]
ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.0, -0.28), frameon=False,
          labelspacing=0.35, borderaxespad=0.4, handlelength=2.2)
save(fig, "figure5_rejoin_cdf.pdf")
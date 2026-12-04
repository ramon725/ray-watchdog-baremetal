# -*- coding: utf-8 -*-
"""Figure 4: T3 per-trial detection time (point plot, no fit)."""
import csv
from figcommon import plt, CM, CSV, BLUE, ORANGE, GREEN, PINK, save
from matplotlib.lines import Line2D

rows = list(csv.DictReader(open(CSV, newline="", encoding="utf-8")))
rows = [r for r in rows if r["result"].strip().upper() == "SUCCESS"]
x = [int(r["trial_id"]) for r in rows]
td = [float(r["t_detect_s"]) for r in rows]
wait = [int(float(r["phase_offset_s"])) for r in rows]
mean = sum(td) / len(td)
print("detect mean =", round(mean, 2))

fig, ax = plt.subplots(figsize=(8.5 * CM, 8.4 * CM))
fig.subplots_adjust(left=0.15, right=0.97, top=0.97, bottom=0.40)
ax.axhline(15, color=ORANGE, ls="--", lw=1.0, zorder=1)
ax.axhline(7.5, color=PINK, ls="-.", lw=1.0, zorder=1)
ax.axhline(mean, color=GREEN, ls=":", lw=1.1, zorder=1)
ax.scatter(x, td, s=22, color=BLUE, zorder=3, edgecolor="white", linewidth=0.4)
ax.set_xlim(0.4, 10.6); ax.set_ylim(0, 16.5)
ax.set_xticks(x)
ax.set_ylabel(r"$t_{\mathrm{detect}}$ (s)")
ax.set_xlabel("trial id", labelpad=20)
for xi, w in zip(x, wait):
    ax.annotate(str(w), (xi, -0.10), xycoords=("data", "axes fraction"),
                ha="center", va="top", fontsize=8, color="0.35",
                annotation_clip=False)
ax.annotate("wait (s):", (0.45, -0.10), xycoords=("data", "axes fraction"),
            ha="right", va="top", fontsize=8, color="0.35", annotation_clip=False)
handles = [
    Line2D([], [], color=PINK, ls="-.", lw=1.0,
           label="theoretical uniform-phase mean 7.5 s\n(analytical reference)"),
    Line2D([], [], color=GREEN, ls=":", lw=1.1, label="sample mean 8.3 s"),
    Line2D([], [], color=ORANGE, ls="--", lw=1.0, label="patrol period T = 15 s"),
]
ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.0, -0.34),
          frameon=False, labelspacing=0.35, borderaxespad=0, handlelength=2.2)
save(fig, "figure4_detect_phase.pdf")
# -*- coding: utf-8 -*-
"""Figure 3: T5 failure-loop schematic timeline (two cycles) + measured anchors."""
from figcommon import plt, CM, BLUE, ORANGE, GREEN, PINK, save
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = plt.subplots(figsize=(17.5 * CM, 8.0 * CM))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")


def box(x0, x1, y0, y1, ec, fc, s):
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0,
                 boxstyle="round,pad=0.3", ec=ec, fc=fc, lw=0.9, zorder=2))
    ax.text((x0 + x1) / 2, (y0 + y1) / 2, s, ha="center", va="center",
            fontsize=8, zorder=4)


def arrow(p0, p1):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=7,
                 color="0.3", lw=0.9, zorder=3, shrinkA=0, shrinkB=0))


ax.text(98, 97, "schematic (not to scale)", ha="right", va="center",
        fontsize=8, style="italic", color="0.35")

for y0, y1, tag in [(74, 90, "cycle k"), (44, 60, "cycle k+1")]:
    ym = (y0 + y1) / 2
    ax.text(2, y1 + 2.5, tag, ha="left", fontsize=8, color="0.4")
    box(2, 14, y0, y1, BLUE, "#EAF3FA", "raylet start\n& join")
    box(16, 44, y0, y1, PINK, "#F9EEF5",
        "~30 s: GCS reverse\nhealth-check failures\n(5 × 6 s)")
    box(46, 62, y0, y1, ORANGE, "#FBF0E8", "marked dead;\nraylet self-exit")
    box(64, 96, y0, y1, GREEN, "#EAF6F1",
        "watchdog detect (≤15 s)\n+ clean + restart")
    arrow((14, ym), (16, ym)); arrow((44, ym), (46, ym)); arrow((62, ym), (64, ym))
    yr = y0 - 5
    ax.plot([80, 80, 8], [y0, yr, yr], color="0.3", lw=0.9, zorder=3)
    arrow((8, yr), (8, y0))
    ax.text(44, yr, "period ~35 s", ha="center", va="center", fontsize=8,
            bbox=dict(fc="white", ec="none", pad=0.8), zorder=5)

ax.plot(3, 26, marker="D", ms=5, color=ORANGE, ls="none")
ax.text(6, 26, "measured: 35 s dead-verdict period — loops 21:39:02 → 21:39:37 "
        "→ 21:40:11 (T5-03)", ha="left", va="center", fontsize=8, color=ORANGE)
ax.plot(3, 18, marker="s", ms=5, color=GREEN, ls="none")
ax.text(6, 18, "measured: 54 s recovery — 21:42:47 manual ufw allow → 21:43:41 "
        "full membership", ha="left", va="center", fontsize=8, color=GREEN)
ax.text(6, 10, "30 s ≈ typical time-to-declared-dead in the measured scenario, "
        "not a constant", ha="left", va="center", fontsize=8, style="italic",
        color="0.25")

save(fig, "figure3_failure_loop.pdf")
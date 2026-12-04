# -*- coding: utf-8 -*-
"""Figure 2: GCS membership rejoin curves, T2 (a) and T4 (b).
Data: event table sections 1 and 3 (screenshots T2-02 / T4-04)."""
from figcommon import plt, CM, BLUE, ORANGE, save
from matplotlib.lines import Line2D

T2 = [(-9, 10), (-3, 10), (3, 0), (16, 1), (22, 3), (29, 3), (35, 5),
      (41, 5), (47, 5), (53, 5), (59, 5), (65, 6), (71, 8), (77, 10),
      (84, 10), (90, 10), (96, 10), (102, 10), (108, 10), (114, 10),
      (120, 10), (126, 10), (132, 10), (138, 10)]
T4 = [(-18, 10), (-12, 10), (-6, 10), (0, 10), (6, 0), (52, 0), (98, 0),
      (144, 0), (181, 10), (187, 10), (193, 10), (199, 10), (205, 10),
      (212, 10), (218, 10), (224, 10), (230, 10), (237, 10), (243, 10),
      (249, 10), (255, 10), (261, 10), (267, 10), (273, 10), (279, 10),
      (285, 10), (291, 10), (297, 10), (303, 10), (309, 10), (315, 10),
      (321, 10), (327, 10), (332, 10)]
MISSING_A = {3}
MISSING_B = {6, 52, 98, 144}


def draw(ax, pts, missing):
    seg = []
    for x, y in pts:
        if x in missing:
            if len(seg) > 1:
                ax.plot(*zip(*seg), color=BLUE, lw=1.1, marker="o", ms=3.5, zorder=3)
            elif seg:
                ax.plot(*zip(*seg), color=BLUE, lw=0, marker="o", ms=3.5, zorder=3)
            seg = []
        else:
            seg.append((x, y))
    if len(seg) > 1:
        ax.plot(*zip(*seg), color=BLUE, lw=1.1, marker="o", ms=3.5, zorder=3)
    mx = [x for x, y in pts if x in missing]
    ax.plot(mx, [0] * len(mx), ls="none", marker="o", ms=4.5,
            mfc="white", mec=ORANGE, mew=1.1, zorder=4)
    ax.set_ylim(-0.7, 11.8)
    ax.set_yticks(range(0, 11, 2))
    ax.grid(axis="y", color="0.9", lw=0.5, zorder=0)
    ax.set_ylabel("nodes in GCS membership (incl. head)")
    handles = [
        Line2D([], [], color=BLUE, lw=1.1, marker="o", ms=3.5,
               label="GCS membership reading"),
        Line2D([], [], ls="none", marker="o", ms=4.5, mfc="white",
               mec=ORANGE, mew=1.1, label="no reading (head unavailable)"),
    ]
    ax.legend(handles=handles, loc="lower right", framealpha=1,
              edgecolor="0.8", borderpad=0.4, labelspacing=0.35)


def vlabel(ax, x, y, s):
    ax.axvline(x, color="0.45", ls="--", lw=0.8, zorder=1)
    ax.text(x, y, s, rotation=90, va="top", ha="center", fontsize=8,
            color="0.25", bbox=dict(fc="white", ec="none", pad=0.6), zorder=5)


fig, (a, b) = plt.subplots(1, 2, figsize=(17.5 * CM, 7.4 * CM))

draw(a, T2, MISSING_A)
a.set_xlim(-16, 146)
a.set_title("(a) T2: head restart", pad=3)
a.set_xlabel("time since restart command (s)")
vlabel(a, 0, 11.6, "restart command")
vlabel(a, 12, 11.6, "head active")
a.annotate("first full membership: 77 s", xy=(77, 10), xytext=(25, 8.7),
           ha="left", fontsize=8,
           arrowprops=dict(arrowstyle="-|>", color="0.3", lw=0.8))

draw(b, T4, MISSING_B)
b.set_xlim(-26, 342)
b.set_title("(b) T4: head stop / start", pad=3)
b.set_xlabel("time since stop command (s)")
vlabel(b, 0, 11.6, "stop")
vlabel(b, 173, 11.6, "start")
vlabel(b, 177, 6.8, "head active")
b.annotate("first full membership: 181 s after stop\n= 8 s after start",
           xy=(181, 10), xytext=(30, 7.2), ha="left", va="center", fontsize=8,
           bbox=dict(fc="white", ec="none", pad=0.8),
           arrowprops=dict(arrowstyle="-|>", color="0.3", lw=0.8))

fig.tight_layout(pad=0.4, w_pad=1.2)
save(fig, "figure2_rejoin_curves.pdf")
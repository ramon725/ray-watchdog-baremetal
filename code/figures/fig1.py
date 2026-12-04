# -*- coding: utf-8 -*-
"""Figure 1: three-layer watchdog architecture (redrawn from pptx slide 1)."""
from figcommon import plt, CM, BLUE, ORANGE, GREEN, PINK, save
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = plt.subplots(figsize=(17.5 * CM, 8.8 * CM))
fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")


def box(x0, y0, x1, y1, ec, fc="white", lw=0.9):
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0,
                 boxstyle="round,pad=0.4", ec=ec, fc=fc, lw=lw, zorder=2))


def txt(x, y, s, **kw):
    kw.setdefault("fontsize", 8)
    kw.setdefault("ha", "center"); kw.setdefault("va", "center")
    ax.text(x, y, s, zorder=4, **kw)


def arrow(p0, p1, color, ls, lw=1.0):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=7,
                 color=color, linestyle=ls, lw=lw, zorder=3,
                 shrinkA=0, shrinkB=0))

# ---- head node ----
box(2, 46, 28, 96, "0.35", fc="0.97")
txt(4, 92.5, "head node", ha="left", fontweight="bold")
box(4, 62, 26, 88, BLUE, fc="#EAF3FA")
txt(15, 84, "GCS", fontweight="bold", fontsize=9)
txt(15, 79, "(Global Control Service)")
txt(15, 73.5, "port 6379 · session and")
txt(15, 69.5, "node-table management")
box(3, 49, 25, 59, PINK, fc="#F9EEF5")
txt(14, 56.2, "② reverse health check", color=PINK, fontweight="bold")
txt(14, 51.8, "workers: 5 × 6 s → dead", color=PINK)

# ---- worker node ----
box(42, 4, 98, 96, "0.35", fc="0.97")
txt(44, 92.5, "worker node (×9, identical)", ha="left", fontweight="bold")
box(50, 74, 96, 88, GREEN, fc="#EAF6F1")
txt(52, 84.5, "L3  Ray worker layer — raylet", ha="left", fontweight="bold")
txt(52, 78.5, "registers with GCS; subject to GCS health checks", ha="left")
box(50, 38, 96, 68, BLUE, fc="#EAF3FA")
txt(52, 64.5, "L2  watchdog script (patrol period 15 s)", ha="left", fontweight="bold")
txt(52, 59.5, "① local raylet liveness (pgrep)", ha="left", color=BLUE, fontweight="bold")
txt(52, 55, "GCS reachability probe (TCP 6379)", ha="left")
txt(52, 49.5, "on failure: ray stop, purge /tmp/ray,", ha="left")
txt(52, 45, "exit 1 → systemd restarts the service", ha="left")
box(50, 8, 96, 32, ORANGE, fc="#FBF0E8")
txt(52, 28.5, "L1  systemd — ray-worker.service", ha="left", fontweight="bold")
txt(52, 23, "Type=simple · Restart=on-failure · RestartSec=15", ha="left")
txt(52, 18, "ExecStartPre: ray stop, rm -rf /tmp/ray, sleep 15", ha="left")

# ---- intra-worker arrows ----
arrow((60, 32), (60, 38), BLUE, "-")
txt(61.5, 35, "ExecStart", ha="left")
arrow((60, 68), (60, 74), BLUE, "-")
txt(61.5, 71, "start / inspect", ha="left")
# exit-code loop (L2 -> L1)
ax.plot([50, 46, 46], [42, 42, 20], color=ORANGE, lw=1.0, zorder=3)
arrow((46, 20), (50, 20), ORANGE, "-")
txt(44.3, 31, "exit 1 → restart", rotation=90, color=ORANGE)

# ---- cross-node arrows ----
arrow((50, 82), (26, 80), GREEN, ":")            # registration
txt(35, 84.5, "registration", color=GREEN)
arrow((26, 72), (50, 77), PINK, "--")            # GCS reverse health check
txt(35, 70.5, "health check", color=PINK)
arrow((50, 50), (26, 63), PINK, "--")            # watchdog TCP probe
txt(35, 52, "TCP 6379 probe", color=PINK)

# ---- line-type legend (below head box) ----
for y, c, ls, label in [
    (36, BLUE, "-", "startup / manage"),
    (28, PINK, "--", "probe / health check"),
    (20, GREEN, ":", "registration"),
    (12, ORANGE, "-", "exit-1 restart loop"),
]:
    ax.plot([3, 9], [y, y], color=c, ls=ls, lw=1.2)
    txt(10.5, y, label, ha="left")

save(fig, "figure1_watchdog_arch.pdf")
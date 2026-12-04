# -*- coding: utf-8 -*-
"""Shared configuration for the figure scripts (fig1-fig7).

Repository layout assumed:

    <repo>/code/figures/figcommon.py      this file
    <repo>/data/data-*.zip                archives, unpack before running
    <repo>/data/E1/, E2-T3/, ...          after unpacking
    <repo>/data/t3_trials.csv             P2-T3 trial table
    <repo>/figures/out/                   figure output

Run `make data` (or the unzip loop in README) first, then:

    cd code/figures
    python fig1.py
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", ".."))
DATA = os.path.join(REPO, "data")
OUT_DIRS = [os.path.join(REPO, "figures", "out")]
for d in OUT_DIRS:
    os.makedirs(d, exist_ok=True)

# P2-T3 trial table (Figure 4 and Figure 5)
CSV = os.path.join(DATA, "t3_trials.csv")

# Frozen per-round data (Figures 6 and 7). Unpack data/data-*.zip first.
E1 = os.path.join(DATA, "E1")
E2T3 = os.path.join(DATA, "E2-T3")
E2HEAD = os.path.join(DATA, "E2-head")
E3 = os.path.join(DATA, "E3")

CM = 1 / 2.54
BLUE, ORANGE, GREEN, PINK = "#0072B2", "#D55E00", "#009E73", "#CC79A7"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans"],
    "font.size": 8,
    "axes.titlesize": 8,
    "axes.labelsize": 8,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "legend.fontsize": 8,
    "axes.linewidth": 0.7,
    "savefig.facecolor": "white",
})


def save(fig, name):
    paths = []
    for d in OUT_DIRS:
        p = os.path.join(d, name)
        fig.savefig(p, bbox_inches="tight", pad_inches=0.02)
        paths.append(p)
    plt.close(fig)
    for p in paths:
        print(name, "->", p, os.path.getsize(p), "bytes")
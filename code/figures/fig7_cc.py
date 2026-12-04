# -*- coding: utf-8 -*-
"""fig7_cc.py — Figure 7: E2 baseline comparison + E3 outage-window replication.
(a) E2 t_stable by scenario x supervisor (S=systemd baseline, W=watchdog), n=8 each.
(b) E2 detection time t_detect (W: watchdog verdict; T3-S: systemd journal restart
    marker; HD-S: no detection source adjudicated -> omitted).
(c) E3 slowest worker return-to-pool per head event (max pool_rejoin dt0),
    n=5 per tier; 180-s membership deadline (w170 tier adjudicated at 240 s).
Data: 正式数据\\{E2-T3,E2-head,E3}\\...\\analysis\\events.json (frozen adjudication).
Cross-check: 判读汇总-E2E3-20261201.txt (asserts below). Run: python fig7_cc.py
"""
import os, json, glob
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import figcommon as fc

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', 'data'))

def load(pattern):
    out = []
    for p in sorted(glob.glob(os.path.join(ROOT, pattern))):
        with open(p, encoding='utf-8') as f:
            out.append(json.load(f))
    return out

def rel(j, key):
    r = j['result']
    v = r.get(key)
    return None if v is None else v - r['t0']

t3s = load('E2-T3/T3-p*/E2T3-*-S/analysis/events.json')
t3w = load('E2-T3/T3-p*/E2T3-*-W/analysis/events.json')
hds = load('E2-head/HD-p*/E2HD-*-S/analysis/events.json')
hdw = load('E2-head/HD-p*/E2HD-*-W/analysis/events.json')
e3 = {'w10': [], 'w45': [], 'w170': []}
for j in load('E3/w*/E3-e*/analysis/events.json'):
    e3[j['meta']['block_id']].append(j)
assert len(t3s) == len(t3w) == len(hds) == len(hdw) == 8
assert all(len(v) == 5 for v in e3.values())

st = {k: [rel(j, 't_stable') for j in v] for k, v in
      [('T3-S', t3s), ('T3-W', t3w), ('HD-S', hds), ('HD-W', hdw)]}
det = {k: [rel(j, 't_detect') for j in v if rel(j, 't_detect') is not None]
       for k, v in [('T3-S', t3s), ('T3-W', t3w), ('HD-W', hdw)]}
ret = {t: [max(p['dt0'] for p in j['result']['pool_rejoin']) for j in v]
       for t, v in e3.items()}
act = {t: [j['result']['gcs_unavailable']['stop_to_start_s'] for j in v]
       for t, v in e3.items()}
hole = {t: [j['result']['gcs_unavailable']['ok_hole_s'] for j in v]
        for t, v in e3.items()}

# cross-check against 判读汇总-E2E3-20261201.txt (3-decimal means)
for k, m in [('T3-S', 55.120), ('T3-W', 59.566), ('HD-S', 54.356), ('HD-W', 67.410)]:
    assert abs(np.mean(st[k]) - m) < 5e-4, (k, np.mean(st[k]))
for t, m in [('w10', 45.540), ('w45', 65.107), ('w170', 176.377)]:
    assert abs(np.mean(ret[t]) - m) < 5e-4, (t, np.mean(ret[t]))
for t, m in [('w10', 14.216), ('w45', 49.196), ('w170', 174.192)]:
    assert abs(np.mean(act[t]) - m) < 5e-4, (t, np.mean(act[t]))
for t, m in [('w10', 19.647), ('w45', 54.447), ('w170', 179.675)]:
    assert abs(np.mean(hole[t]) - m) < 5e-4, (t, np.mean(hole[t]))
assert max(ret['w170']) < 180.0
print('E2 t_stable means:', {k: round(float(np.mean(v)), 3) for k, v in st.items()})
print('E2 t_detect means:', {k: round(float(np.mean(v)), 3) for k, v in det.items()})
print('E3 slowest-return means:', {t: round(float(np.mean(v)), 3) for t, v in ret.items()})
print('E3 w170 max slowest return:', max(ret['w170']))

fig, axes = plt.subplots(1, 3, figsize=(16.6 * fc.CM, 5.4 * fc.CM))

# (a) E2 t_stable
ax = axes[0]
keys = ['T3-S', 'T3-W', 'HD-S', 'HD-W']
cols = [fc.PINK, fc.BLUE, fc.PINK, fc.BLUE]
for i, (k, c) in enumerate(zip(keys, cols)):
    v = st[k]
    ax.scatter(np.full(len(v), i) + np.linspace(-0.12, 0.12, len(v)), v,
               s=14, color=c, alpha=0.85, zorder=3)
    ax.hlines(np.mean(v), i - 0.2, i + 0.2, color='k', lw=1.2, zorder=4)
ax.axhline(180, ls='--', lw=0.9, color='0.4')
ax.text(0.02, 182, '180 s deadline', transform=ax.get_yaxis_transform(),
        ha='left', va='bottom', fontsize=6.5, color='0.3')
ax.set_xticks(range(4)); ax.set_xticklabels(keys, fontsize=7)
ax.set_ylabel(r'$t_{\mathrm{stable}}$ (s)'); ax.set_ylim(0, 200)
ax.set_title('(a) E2: stability-window completion', fontsize=8)
handles = [Line2D([], [], color=fc.PINK, marker='o', ls='none', markersize=4,
                  label='S = systemd baseline'),
           Line2D([], [], color=fc.BLUE, marker='o', ls='none', markersize=4,
                  label='W = watchdog (n=8 each)')]
ax.legend(handles=handles, loc='lower right', frameon=False, fontsize=6.5)

# (b) E2 detection
ax = axes[1]
keys = ['T3-S', 'T3-W', 'HD-W']
cols = [fc.PINK, fc.BLUE, fc.BLUE]
for i, (k, c) in enumerate(zip(keys, cols)):
    v = det[k]
    ax.scatter(np.full(len(v), i) + np.linspace(-0.12, 0.12, len(v)), v,
               s=14, color=c, alpha=0.85, zorder=3)
    ax.hlines(np.mean(v), i - 0.2, i + 0.2, color='k', lw=1.2, zorder=4)
ax.set_xticks(range(3)); ax.set_xticklabels(keys, fontsize=7)
ax.set_ylabel(r'$t_{\mathrm{detect}}$ (s)'); ax.set_ylim(0, 55)
ax.set_title('(b) E2: detection time', fontsize=8)
ax.text(0.02, 0.97, 'T3-S: journal restart marker\nHD-S: no detection source',
        transform=ax.transAxes, va='top', fontsize=6.5, color='0.3')

# (c) E3 slowest return-to-pool
ax = axes[2]
tiers = ['w10', 'w45', 'w170']
for i, t in enumerate(tiers):
    v = ret[t]
    ax.scatter(np.full(len(v), i) + np.linspace(-0.12, 0.12, len(v)), v,
               s=14, color=fc.BLUE, alpha=0.85, zorder=3)
    ax.hlines(np.mean(v), i - 0.2, i + 0.2, color='k', lw=1.2, zorder=4)
ax.axhline(180, ls='--', lw=0.9, color='0.4')
ax.text(2.45, 182, '180 s deadline', ha='right', fontsize=6.5, color='0.3')
ax.set_xticks(range(3)); ax.set_xticklabels(['10 s', '45 s', '170 s'], fontsize=7)
ax.set_xlabel('nominal outage window')
ax.set_ylabel('slowest worker return (s)'); ax.set_ylim(0, 200)
ax.set_title('(c) E3: full-pool return (n=5/tier)', fontsize=8)

fig.tight_layout(pad=0.6)
fc.save(fig, 'figure7_cc_e2e3.pdf')
print('fig7 done')

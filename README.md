# Watchdog-based self-healing for Ray clusters on bare-metal servers

Reproduction package for the manuscript *"Watchdog-based self-healing for Ray clusters on bare-metal servers: a bounded empirical deployment study"*, submitted to **Software: Practice and Experience** (Wiley) as an Experience Report.

This repository contains the complete watchdog implementation, the systemd unit files, the fault-injection and measurement harness, and the per-trial data of all 71 experimental rounds reported in the paper.

## What the problem is

On bare-metal servers without a cluster orchestrator, a Ray worker can be simultaneously *registered*, *process-alive*, *control-plane-healthy* and *task-recoverable* in four different senses. Conflating these senses produces nodes that are repeatedly declared dead while dashboards still report them online. A watchdog that only checks "is the process running" keeps reviving a worker that the GCS has already marked dead, turning a single misconfiguration into an unbounded failure loop.

## Repository layout

```
code/
  ray-worker-watchdog.sh        watchdog v3.1 (27 lines), 15 s patrol
  ray-worker.service            production systemd unit (Type=simple, Restart=always)
  ray-worker-baseline.service   baseline unit used for the E2 control condition
  run_round.sh                  single-round driver: mark, inject, sample, collect, analyse
  run_batch.sh                  batch driver over a round list
  e2_scheme.sh                  E2 supervisor/scenario scheme (S vs W, T3 vs HEAD)
  worker_sampler.sh             per-worker event sampler
  gcs_poller.py                 GCS node-table poller (head side)
  gcs_poller_loop.sh            poller wrapper
  gen_schedule.py               randomised round-order generator (seeded)
  analyze_round.py              per-round analysis: parse marks, align clocks, emit main-analyzed.csv
  pack_incremental.sh           segmented retrieval of large GCS event streams
  unpack_incremental.py         hash-chained reassembly and verification of the segments
  figures/
    figcommon.py                shared style, output paths, data paths
    fig1.py ... fig5.py         figures 1-5 (rejoin curves, failure loop, detect phase, CDF)
    fig6_cc.py                  figure 6, E1 replication + blind-zone simulation
    fig7_cc.py                  figure 7, E2 baseline comparison + E3 outage replication
```

`code/figures/` regenerates every figure in the paper from the unpacked data. Run
`unzip` on `data/data-*.zip` first, then:

```bash
cd code/figures
python fig1.py          # ... and fig2.py through fig7_cc.py
```

Output lands in `figures/out/`. Requirements: `matplotlib` and `numpy`; the
remaining scripts use the standard library only, except `analyze_round.py`,
which also uses `pandas`. Regenerating figures 4 and 5 additionally needs
`data/t3_trials.csv`, which is shipped alongside the archives.

data/
  data-E1.zip           24 rounds  (baseline vs watchdog, two worker hosts)
  data-E2-T3.zip        16 rounds  (T3 supervisor x scenario, n=8 per cell)
  data-E2-head.zip      16 rounds  (head-side replication)
  data-E3.zip           15 rounds  (nine-worker outage, three tiers)
  data-obs-E2.zip       observability blind-zone simulation
  data-manifests.zip    per-round collection manifests and transfer receipts
  t3_trials.csv         P2-T3 trial table (inputs to figures 4 and 5)
```

The data are distributed as six archives rather than as loose directories, so
that the whole repository can be uploaded through a browser in one pass (the
GitHub web uploader accepts at most 100 files per commit and 25 MiB per file;
the loose tree is 1624 files). Unpack them in place before use:

```bash
cd data
for f in data-*.zip; do unzip -q "$f"; done
```

This recreates `data/E1/`, `data/E2-T3/`, `data/E2-head/`, `data/E3/`,
`data/obs-E2/` and `data/manifests/` with the original paths intact.

Round directories contain the raw evidence (`marks.csv`, `session.log`, `phases.log`, `pre_*.txt`, `worker_events.csv.seg`, `gcs_events.csv.seg`) and the derived analysis (`analysis/main-analyzed.csv`, `analysis/events.json`, `analysis/report.md`).

`*.seg` files are the segmented form of the large event streams produced during retrieval; `unpack_incremental.py` reassembles and verifies them against the hash chain in `manifests/`.

## Build and run

The watchdog needs no build step. On each worker node:

```bash
sudo install -m 755 ray-worker-watchdog.sh /usr/local/bin/
sudo install -m 644 ray-worker.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now ray-worker.service
```

Set `HEAD_ADDR` and `RAY_BIN` at the top of the script to match your site. The version used in the paper hard-codes `HEAD_ADDR="192.168.2.11:6379"` and `RAY_BIN=/home/dhadmin/cluster-env/bin/ray`; both are site-specific and must be edited before use.

The analysis scripts need Python 3.8+ and the standard library only, except `analyze_round.py`, which also uses `pandas`.

## Environment used in the paper

Ten Dell Precision 3571 mobile workstations (i9-12900H, RTX A2000 Laptop 8 GB, 32 GB RAM), native Ubuntu 26.04, no virtualization layer, Ray 2.59.0 identical on head and workers, one internal `192.168.2.0/24` segment, ufw whitelist firewall. Node 001 is the head (`192.168.2.11`), nodes 002-010 are workers (`192.168.2.12`-`192.168.2.20`). The GPUs were part of the pooled hardware; **no GPU workload was executed in this study**.

## Scope of the empirical claims

The study is bounded by design and the paper states the bounds explicitly:

- 71 rounds in total: E1 24, E2-T3 16, E2-head 16, E3 15.
- 65 rounds reached `SUCCESS_STABLE`; 6 were recorded as `SCENARIO_NOT_REALIZED` and are reported as such rather than excluded.
- The cluster is ten identical machines on one segment. Nothing here establishes behaviour at rack scale, across subnets, under a scheduler, or under GPU load.
- All timings are wall-clock on this hardware; the 15 s patrol is a parameter of the deployed configuration, not a tuned optimum.

## Data and code availability

Code and data in this repository are released to support reproduction of the published results. See `LICENSE` for the code licence and `LICENSE-data` for the data licence. If you use this material, cite the paper (see `CITATION.cff`).

The raw GCS and worker event streams are included as segmented files because of their size. They are the evidence behind every number in the paper, including the rounds that did not realise their intended scenario.

## Contact

Chen Ma, School of Humanities, Shanghai Normal University, 100 Guilin Road, Xuhui District, Shanghai 200234, China.
Email: ramon_ma@outlook.com — ORCID: 0009-0004-1388-1262
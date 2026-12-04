#!/bin/bash
# E2 方案切换 + 无注入观察窗（协议 §6「每区组每方案 10–20 min」；2026-11-27 附录 C.6）
# 用法: bash e2_scheme.sh <worker_ip> <W|S> <obs_min> <label>
#   obs_min=0 → 只切换+核验，不计时（批末复原 / 预切换用）
# 幂等：方案已就位则跳过切换；切换后等全池 10 Alive + 45 s 静置再计时
# 红线：不改 watchdog/unit 基线内容；不改原始流；不注入任何故障
set -u
IP="${1:?ip}"; SCHEME="${2:?W|S}"; OBS_MIN="${3:-10}"; LABEL="${4:-nod}"
ROOT="$HOME/cc-exp-20261122"
HEAD_IP=192.168.2.11
SSHOPT="-o ConnectTimeout=6 -o StrictHostKeyChecking=accept-new"
OUT="$ROOT/obs/E2"; mkdir -p "$OUT"
LOG="$OUT/${LABEL}.log"
BASESRC=""
for cand in "$ROOT/scripts/ray-worker-baseline.service" "$ROOT/ray-worker-baseline.service"; do
  [ -f "$cand" ] && { BASESRC="$cand"; break; }
done
BASE_SHA=e01af789a0bfea1a5e56446ce002befd8b9fea15a480bc2e067ef5f7d90e230d
WD_SHA=ab0fad1e7537f4d038299c5bf64e48b53ca083b173d0e80a5f209c2bbd78f3a7
UNIT_SHA=11b7475dea4dd9c46a634233f2508e28211f4d0d5180024a75e7e7bc42bb2162

mark(){ local t; t=$(date +%s.%N); echo "===MARK $1 $t" | tee -a "$LOG"; }
rsh(){ ssh $SSHOPT "dhadmin@$IP" "$1" 2>&1; }
rsudo(){ ssh -tt $SSHOPT "dhadmin@$IP" "LC_ALL=C $1" 2>&1 | tr -d '\r'; }

echo "== E2-SCHEME $LABEL ip=$IP want=$SCHEME obs=${OBS_MIN}min $(date -u +%FT%TZ) ==" | tee -a "$LOG"

########## 1) 切换（幂等） ##########
if [ "$SCHEME" = W ]; then
  ST=$(rsh "systemctl is-active ray-worker.service; systemctl is-active ray-worker-baseline.service")
  echo "$ST" | tee -a "$LOG"
  if [ "$(echo "$ST" | sed -n 1p)" = active ] && [ "$(echo "$ST" | sed -n 2p)" != active ]; then
    echo "SCHEME_ALREADY W" | tee -a "$LOG"
  else
    rsudo "sudo systemctl disable --now ray-worker-baseline.service" | tee -a "$LOG"
    rsudo "sudo systemctl enable --now ray-worker.service" | tee -a "$LOG"
    echo "SCHEME_SWITCHED W" | tee -a "$LOG"
  fi
  V=$(rsh "sha256sum /usr/local/bin/ray-worker-watchdog.sh; systemctl cat ray-worker.service | sha256sum; systemctl is-active ray-worker.service")
  echo "$V" >> "$LOG"
  echo "$V" | grep -q "$WD_SHA" && echo "$V" | grep -q "$UNIT_SHA" && [ "$(echo "$V" | grep -cx active)" = 1 ] \
    || { echo "[FAIL] W 方案核验不符（见 $LOG）"; exit 3; }
  echo "W_VERIFY_OK" | tee -a "$LOG"
else
  [ -f "$BASESRC" ] || { echo "[FAIL] 缺基线源件 $BASESRC"; exit 2; }
  HB=$(sha256sum "$BASESRC" | cut -d' ' -f1)
  [ "$HB" = "$BASE_SHA" ] || { echo "[FAIL] 基线源件哈希不符 $HB"; exit 2; }
  ST=$(rsh "systemctl is-active ray-worker-baseline.service; systemctl is-active ray-worker.service")
  echo "$ST" | tee -a "$LOG"
  if [ "$(echo "$ST" | sed -n 1p)" = active ] && [ "$(echo "$ST" | sed -n 2p)" = inactive ]; then
    echo "SCHEME_ALREADY S" | tee -a "$LOG"
  else
    rsudo "sudo systemctl disable --now ray-worker.service" | tee -a "$LOG"
    scp -q $SSHOPT "$BASESRC" "dhadmin@$IP:/tmp/ray-worker-baseline.service" || { echo "[FAIL] 基线 unit 传输失败"; exit 2; }
    rsudo "sudo install -m 644 /tmp/ray-worker-baseline.service /etc/systemd/system/ray-worker-baseline.service" | tee -a "$LOG"
    rsudo "sudo systemctl daemon-reload" | tee -a "$LOG"
    rsudo "sudo systemctl enable --now ray-worker-baseline.service" | tee -a "$LOG"
    echo "SCHEME_SWITCHED S" | tee -a "$LOG"
  fi
  V=$(rsh "sha256sum /etc/systemd/system/ray-worker-baseline.service; systemctl is-active ray-worker-baseline.service; systemctl is-active ray-worker.service")
  echo "$V" >> "$LOG"
  echo "$V" | grep -q "$BASE_SHA" && [ "$(echo "$V" | grep -cx active)" = 1 ] && [ "$(echo "$V" | grep -cx inactive)" = 1 ] \
    || { echo "[FAIL] S 方案核验不符（见 $LOG）"; exit 4; }
  echo "S_VERIFY_OK" | tee -a "$LOG"
fi

########## 2) 等全池 10 Alive（最多 180 s） ##########
i=0; POOL=0
while [ $i -lt 36 ]; do
  ssh $SSHOPT "dhadmin@$HEAD_IP" "tail -6 /tmp/e_gcs_events.csv" > /tmp/_e2_pool.csv 2>/dev/null
  if python3 - /tmp/_e2_pool.csv <<'PYEOF'
import sys, json
dec = json.JSONDecoder()
rows = [l.rstrip("\n") for l in open(sys.argv[1], encoding="utf-8", errors="replace") if l.strip()]
ok = 0
for l in rows[-5:]:
    p = l.split(",", 4)
    if len(p) < 5 or p[3] != "OK":
        continue
    nodes, _ = dec.raw_decode(p[4])
    ok += 1 if sum(1 for n in nodes if n["Alive"]) == 10 else 0
sys.exit(0 if ok == 5 else 1)
PYEOF
  then POOL=1; break; fi
  sleep 5; i=$((i+1))
done
[ "$POOL" = 1 ] || { echo "[FAIL] 切换后池未在 180 s 内恢复 10 Alive"; exit 5; }
echo "POOL_OK $(date +%s.%N)" | tee -a "$LOG"
echo "SETTLE 45 s" | tee -a "$LOG"; sleep 45

if [ "$OBS_MIN" = 0 ]; then
  echo "== SCHEME_READY $SCHEME（无观察窗）==" | tee -a "$LOG"
  exit 0
fi

########## 3) 无注入观察窗 ##########
SZ_WD=$(rsh "stat -c %s /tmp/ray-watchdog.log" | tr -d '\r')
SZ_WE=$(rsh "stat -c %s /tmp/e_worker_events.csv" | tr -d '\r')
T0=$(date +%s.%N); mark obs_begin
sleep $((OBS_MIN*60))
T1=$(date +%s.%N); mark obs_end
WD_NEW=$(rsh "tail -c +$((SZ_WD+1)) /tmp/ray-watchdog.log | grep -c 'loop:'" | tr -d '\r')
WE_NEW=$(rsh "stat -c %s /tmp/e_worker_events.csv" | tr -d '\r')
if [ "$SCHEME" = W ]; then JUNIT=ray-worker.service; else JUNIT=ray-worker-baseline; fi
RJ=$(rsudo "sudo journalctl -u $JUNIT -o short-iso --no-pager --since '@${T0}' --until '@${T1}'" | grep -cE 'Scheduled restart|Ray runtime started')
echo "OBS_SUMMARY label=$LABEL ip=$IP scheme=$SCHEME dur_s=$(awk -v a=$T0 -v b=$T1 'BEGIN{printf "%.3f", b-a}') watchdog_loop_new=$WD_NEW worker_bytes_delta=$((WE_NEW-SZ_WE)) unit_restart_markers=$RJ" | tee -a "$LOG"
echo "== OBS_DONE $LABEL ==" | tee -a "$LOG"
exit 0

#!/bin/bash
# ray-worker-watchdog v3.1 2026-10-19 (paste-safe, no line continuations)
HEAD_ADDR="192.168.2.11:6379"
RAY_BIN="/home/dhadmin/cluster-env/bin/ray"
NODE_IP=$(hostname -I | cut -d " " -f1)
LOG=/tmp/ray-watchdog.log
start_ray() {
  rm -rf /tmp/ray
  "$RAY_BIN" start --address="$HEAD_ADDR" --num-cpus=0 --num-gpus=1 --node-ip-address="$NODE_IP" >> "$LOG" 2>&1
}
pgrep -x raylet >/dev/null 2>&1
if [ $? -ne 0 ]; then
  echo "[$(date)] init: raylet absent -> start" >> "$LOG"
  start_ray
else
  echo "[$(date)] init: raylet already running -> skip" >> "$LOG"
fi
while true; do
  sleep 15
  pgrep -x raylet >/dev/null 2>&1
  if [ $? -ne 0 ]; then
    echo "[$(date)] loop: raylet dead -> clean restart" >> "$LOG"
    "$RAY_BIN" stop --force 2>/dev/null
    sleep 2
    start_ray
  fi
done

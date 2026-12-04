#!/bin/bash
# CC 补充实验 · 批量执行器 run_batch.sh（执行宿主=002/.12）
# 2026-11-27 提速条款 A（冻结记录附录 C）；run_round.sh 冻结本体与哈希不动。
# 用法: bash run_batch.sh <起始行> <结束行>
#   行号=随机排列表.csv 数据行（不含表头，1 起，含两端）
#   批前: §9 全池背景复核（只读）
#   轮间: 45 s 全池稳定确认 -> E1-C/D ufw 恢复核对 -> >=60 s 冷却
#   任一轮 run_round 非零退出 / 闸门失败 = BATCH_STOP（不自动修复现场）
#   批末: pack_incremental.sh 增量打包（条款 B/C），输出 /tmp/batch-*.tar.xz|.gz
# 红线: FORCE 禁用；原始流零改动；sudo 密码点仍需用户在场输入。
set -u
ROOT="$HOME/cc-exp-20261122"
HEAD_IP=192.168.2.11
SSHOPT="-o ConnectTimeout=6 -o StrictHostKeyChecking=accept-new"
[ $# -eq 2 ] || { echo "用法: bash run_batch.sh <起始行> <结束行>"; exit 2; }
FROM="$1"; TO="$2"
case "$FROM$TO" in *[!0-9]*) echo "行号须为整数"; exit 2;; esac
[ "$FROM" -ge 1 ] && [ "$TO" -ge "$FROM" ] || { echo "行范围非法"; exit 2; }

# script(1) 全程会话记录（BB_WRAPPED 防递归）
if [ "${BB_WRAPPED:-0}" != "1" ]; then
  mkdir -p "$ROOT/batchlogs"
  export BB_WRAPPED=1
  exec script -q -f "$ROOT/batchlogs/batch-${FROM}-${TO}.log" -c "bash $0 $FROM $TO"
fi
unset FORCE 2>/dev/null || true

echo "== BATCH $FROM-$TO 开始 $(date -u +%FT%TZ) =="

########## 批前 §9 背景复核（只读；2026-11-27 修订：排除 Ray 常驻代理与本实验 gcs_poller driver job，见附录 C.2） ##########
BG_OK=1
for i in $(seq 11 20); do
  echo "== BG 192.168.2.$i =="
  OUT=$(ssh $SSHOPT "dhadmin@192.168.2.$i" "pgrep -af '[r]ay::' | grep -vE 'IDLE|ray::DashboardAgent|ray::RuntimeEnvAgent' || echo RAY_TASK_NONE; pgrep -af '[t]hemaverse|[c]luster_run' || echo THEMVERSE_NONE; pgrep -af '[l]lama-server|[o]llama' || echo LLM_NONE" 2>&1)
  echo "$OUT"
  if [ "$(echo "$OUT" | wc -l)" != 3 ] || [ "$(echo "$OUT" | grep -c 'NONE$')" != 3 ]; then BG_OK=0; fi
done
echo "== head ray job list（已排除本实验 gcs_poller.py driver job） =="
JOBS=$(ssh $SSHOPT "dhadmin@$HEAD_IP" "~/ray-cluster/.venv/bin/ray job list 2>&1" | grep -v 'gcs_poller.py')
echo "$JOBS"
if echo "$JOBS" | grep -Eq 'RUNNING|PENDING'; then BG_OK=0; fi
[ "$BG_OK" = 1 ] || { echo "BATCH_STOP background_recheck（见上方输出，人工判读后再开批）"; exit 5; }
echo "== BG-RECHECK OK =="

########## 全池稳定闸门（与 run_round.sh 轮前闸门同口径） ##########
pool_gate(){ # pool_gate <worker_ip>
  local now we ge ok pair
  now=$(date +%s.%N)
  we=$(ssh $SSHOPT "dhadmin@$1" "tail -1 /tmp/e_worker_events.csv | cut -d, -f1" 2>/dev/null || echo "")
  ge=$(ssh $SSHOPT "dhadmin@$HEAD_IP" "tail -1 /tmp/e_gcs_events.csv | cut -d, -f2" 2>/dev/null || echo "")
  for pair in "worker:$we" "gcs:$ge"; do
    ok=$(awk -v n="$now" -v e="${pair#*:}" 'BEGIN{print (e!="" && n-e<5 && n-e>-5)?1:0}')
    [ "$ok" = 1 ] || { echo "[FAIL] ${pair%%:*} 流不新鲜（末行 epoch=${pair#*:}，now=$now）"; return 1; }
  done
  ssh $SSHOPT "dhadmin@$HEAD_IP" "tail -50 /tmp/e_gcs_events.csv" > /tmp/batch_gate_tail.csv || return 1
  python3 - /tmp/batch_gate_tail.csv <<'PYEOF'
import sys, json
dec = json.JSONDecoder()
rows = [l.rstrip("\n") for l in open(sys.argv[1], encoding="utf-8", errors="replace") if l.strip()]
assert len(rows) >= 10, "gcs 末段不足 10 行"
for l in rows[-50:]:
    p = l.split(",", 4)
    if p[3] != "OK": sys.exit("存在非 OK 读数: " + p[3])
    nodes, _ = dec.raw_decode(p[4])
    if sum(1 for n in nodes if n["Alive"]) != 10: sys.exit("Alive != 10")
PYEOF
}

########## 逐轮执行 ##########
mapfile -t ROWS < <(tail -n +2 "$ROOT/随机排列表.csv" | tr -d '\r' | sed -n "${FROM},${TO}p")
[ "${#ROWS[@]}" -eq $((TO-FROM+1)) ] || { echo "BATCH_STOP schedule_rows（实得 ${#ROWS[@]} 行，期望 $((TO-FROM+1))）"; exit 2; }
DIRS=(); WIPS=(); E2_SEEN=0
for row in "${ROWS[@]}"; do
  IFS=, read -r EXP SESS BLOCK PAIR SEQ RUN COND SUP WIP NOTES <<< "$row"
  # E2：轮前方案切换 + 无注入观察窗（协议 §6；附录 C.6；SUP 即方案 W/S，HEAD 轮同）
  if [ "${EXP#E2}" != "$EXP" ]; then
    E2_SEEN=1; WIPS+=("$WIP")
    echo "== SCHEME-PREP $RUN scheme=$SUP obs=${E2_OBS:-10}min $(date -u +%FT%TZ) =="
    bash "$ROOT/scripts/e2_scheme.sh" "$WIP" "$SUP" "${E2_OBS:-10}" "$RUN"
    rc=$?
    [ "$rc" = 0 ] || { echo "BATCH_STOP scheme_prep rc=$rc run=$RUN"; exit 9; }
  fi
  echo "== ROUND $RUN ($EXP/$COND sup=$SUP ip=$WIP) $(date -u +%FT%TZ) =="
  bash "$ROOT/scripts/run_round.sh" "$EXP" "$COND" "$RUN" "$BLOCK" "$SUP" "$WIP"
  rc=$?
  [ "$rc" = 0 ] || { echo "BATCH_STOP run_round rc=$rc run=$RUN"; exit 1; }
  DIRS+=("$EXP/$BLOCK/$RUN")
  # E1-C/D 轮后 ufw 恢复核对（只读；sudo 密码点）
  if [ "$EXP" = E1 ] && { [ "$COND" = C ] || [ "$COND" = D ]; }; then
    UFW=$(ssh $SSHOPT -tt "dhadmin@$WIP" "LC_ALL=C sudo ufw status numbered; echo ---verbose---; LC_ALL=C sudo ufw status verbose" 2>&1 | tr -d '\r')
    echo "$UFW"
    echo "$UFW" | grep -Eq 'ALLOW IN.*192\.168\.2\.0/24|192\.168\.2\.0/24.*ALLOW' || { echo "BATCH_STOP ufw_not_restored run=$RUN"; exit 6; }
    echo "$UFW" | grep -Eq 'on \(low\)' || { echo "BATCH_STOP ufw_logging_not_low run=$RUN"; exit 6; }
    echo "== UFW-RESTORED OK $RUN =="
  fi
  # 轮后全池稳定确认 45 s（sleep 45 后核末 50 行≈50 s 历史全 OK+10 Alive，覆盖 45 s 窗）
  sleep 45
  pool_gate "$WIP" || { echo "BATCH_STOP post_stability run=$RUN"; exit 7; }
  echo "== POST-STABLE OK $RUN $(date -u +%FT%TZ) =="
  sleep 60
done

########## 批末方案复原（E2 批：worker 一律回 W 生产配置） ##########
if [ "$E2_SEEN" = 1 ]; then
  echo "== 批末方案复原 W =="
  for ip in $(printf '%s\n' "${WIPS[@]}" | sort -u); do
    bash "$ROOT/scripts/e2_scheme.sh" "$ip" W 0 "BATCH_RESTORE-${ip##*.}" || { echo "BATCH_STOP scheme_restore ip=$ip"; exit 10; }
  done
fi

########## 批末增量打包（条款 B/C） ##########
echo "== BATCH 轮次完成，开始打包 =="
bash "$ROOT/scripts/pack_incremental.sh" "${DIRS[@]}" || { echo "BATCH_STOP pack"; exit 8; }
echo "BATCH_DONE $FROM-$TO"

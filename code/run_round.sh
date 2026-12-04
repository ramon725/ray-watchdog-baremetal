#!/bin/bash
# CC 补充实验 · 轮次执行器 run_round.sh（SOP 附录 A.3；执行宿主=002/.12）
# 用法: bash run_round.sh <experiment> <condition> <run_id> <block_id> <supervisor> <worker_ip>
#   experiment: E1 | E2-T3 | E2-head | E3
#   condition : E1=A|B|C|D  E2-T3=T3  E2-head=HEAD  E3=10|45|170
#   supervisor: W(生产watchdog) | S(基线unit) | NA(不核对)
#   worker_ip : 受测 worker（E2-head/E3 的注入目标是 head，worker_ip 仍填一台在池 worker，
#               用于轮前流新鲜度检查；E3 收卷时另收全池 9 台 .12-.20）
# env: FORCE=1 跳过轮前全池稳定闸门；E1_OBS/E1_RECOBS/E2_OBS 覆盖观察窗秒数
# 红线: 原始流只拉回不改；t_detect/t_proc/t_join/t_stable 离线判，本脚本只记 t0 与上下界。
set -u
ROOT="$HOME/cc-exp-20261122"
HEAD_IP=192.168.2.11
SSHOPT="-o ConnectTimeout=6 -o StrictHostKeyChecking=accept-new"
WD_SHA=ab0fad1e7537f4d038299c5bf64e48b53ca083b173d0e80a5f209c2bbd78f3a7
UNIT_SHA=11b7475dea4dd9c46a634233f2508e28211f4d0d5180024a75e7e7bc42bb2162
BASE_SHA=e01af789a0bfea1a5e56446ce002befd8b9fea15a480bc2e067ef5f7d90e230d
E1_OBS="${E1_OBS:-120}"; E1_RECOBS="${E1_RECOBS:-240}"; E2_OBS="${E2_OBS:-240}"

[ $# -eq 6 ] || { echo "用法: bash run_round.sh <E1|E2-T3|E2-head|E3> <condition> <run_id> <block_id> <W|S|NA> <worker_ip>"; exit 2; }
EXP="$1"; COND="$2"; RUN="$3"; BLOCK="$4"; SUP="$5"; WIP="$6"
case "$EXP" in E1|E2-T3|E2-head|E3) ;; *) echo "非法 experiment: $EXP"; exit 2;; esac
case "$EXP:$COND" in E1:A|E1:B|E1:C|E1:D|E2-T3:T3|E2-head:HEAD|E3:10|E3:45|E3:170) ;; *) echo "condition 与 experiment 不匹配: $EXP/$COND"; exit 2;; esac
case "$SUP" in W|S|NA) ;; *) echo "非法 supervisor: $SUP"; exit 2;; esac
echo "$RUN"   | grep -qE '^[A-Za-z0-9_-]+$' || { echo "run_id 仅允许字母数字_-"; exit 2; }
echo "$BLOCK" | grep -qE '^[A-Za-z0-9_-]+$' || { echo "block_id 仅允许字母数字_-"; exit 2; }
echo "$WIP"   | grep -qE '^192\.168\.2\.[0-9]+$' || { echo "worker_ip 应为 192.168.2.x"; exit 2; }

RD="$ROOT/data/$EXP/$BLOCK/$RUN"
MAIN="$ROOT/main.csv"
MARKS="$RD/marks.csv"; PHASES="$RD/phases.log"; MANIFEST="$RD/collect_manifest.txt"
ABORTED=0; T0LBL=inject_ack; PRE_EPOCH=""

# 防重跑 + script(1) 全程会话记录（仅未 wrap 时检查；RR_WRAPPED 防递归）
if [ "${RR_WRAPPED:-0}" != "1" ]; then
  [ -d "$RD" ] && { echo "拒绝: 轮目录已存在 $RD"; exit 3; }
  if [ -f "$MAIN" ] && grep -q "^$RUN," "$MAIN"; then echo "拒绝: run_id 已在 main.csv: $RUN"; exit 3; fi
  mkdir -p "$RD"
  export RR_WRAPPED=1
  exec script -q -f "$RD/session.log" -c "bash $0 $EXP $COND $RUN $BLOCK $SUP $WIP"
fi

echo "label,epoch_send,epoch_ack,iso,detail" > "$MARKS"
: > "$PHASES"; : > "$MANIFEST"
trap 'ABORTED=1; echo "[INT] 收到中止信号：将恢复现场并收卷（ABORTED）"' INT

mark(){ local e; e=$(date +%s.%N); echo "$1,$e,$e,$(date -u +%Y-%m-%dT%H:%M:%S%z),${2:-}" >> "$MARKS"; }
rsh(){ ssh $SSHOPT "dhadmin@$1" "$2"; }
rsudo(){ ssh $SSHOPT -tt "dhadmin@$1" "$2"; }   # sudo 批处理：每 ssh 会话一次密码
rmark(){ echo "echo ===MARK $1 \$(date +%s.%N)==="; }  # 远程打戳片段（转义防本地展开）
sleep_int(){ sleep "$1" & wait $! || true; }    # 可中断 sleep：trap INT 即时生效
pull(){ # pull <ip> <远程路径> <本地文件名>
  if scp $SSHOPT "dhadmin@$1:$2" "$RD/$3" >/dev/null 2>&1; then
    echo "OK $3 <- $1:$2" >> "$MANIFEST"
  else
    echo "MISSING $3 <- $1:$2" >> "$MANIFEST"; echo "[WARN] 拉取失败: $1:$2"
  fi
}

write_main(){ # write_main <outcome> <manual_action>
  local t0 ord ch ft
  t0=$(awk -F, -v l="${T0LBL}_remote" '$1==l{print $2}' "$MARKS" | tail -1)
  if [ -f "$MAIN" ]; then
    ord=$(( $(awk -F, -v e="$EXP" -v b="$BLOCK" '$3==e && $2==b' "$MAIN" | wc -l) + 1 ))
  else
    ord=1; echo "run_id,block_id,experiment,condition,supervisor,host_id,fault_type,order,config_hash,t0,t_detect,t_proc,t_join,t_stable,t_head_down,t_head_ready,old_node_id,new_node_id,outcome,timeout,manual_action,evidence_pointer" > "$MAIN"
  fi
  case "$SUP" in W) ch="$UNIT_SHA";; S) ch="$BASE_SHA";; *) ch=NA;; esac
  case "$COND" in A) ft=none;; B) ft=service_restart;; C) ft=policy_restrict;; D) ft=policy_plus_restart;; T3) ft=process_kill;; HEAD) ft=head_restart;; *) ft=head_stop_start;; esac
  echo "$RUN,$BLOCK,$EXP,$COND,$SUP,$WIP,$ft,$ord,$ch,$t0,,,,,,,,,$1,,$2,data/$EXP/$BLOCK/$RUN" >> "$MAIN"
}

finish(){ # finish <outcome> <manual_action> —— 提取远程戳、写 meta 与主行、提示
  tr -d '\r' < "$PHASES" | grep -oE '===MARK [A-Za-z0-9_]+ [0-9]+\.[0-9]+' | awk '{print $2"_remote,"$3","$3",,remote_stamp"}' >> "$MARKS"
  { echo "run_id=$RUN"; echo "block_id=$BLOCK"; echo "experiment=$EXP"; echo "condition=$COND"
    echo "supervisor=$SUP"; echo "worker_ip=$WIP"; echo "head_ip=$HEAD_IP"
    echo "pre_epoch=$PRE_EPOCH"; echo "t0_label=${T0LBL}_remote"
    echo "e1_obs=$E1_OBS"; echo "e1_recobs=$E1_RECOBS"; echo "e2_obs=$E2_OBS"
    echo "aborted=$ABORTED"; echo "force=${FORCE:-0}"; } > "$RD/run_meta.txt"
  write_main "$1" "$2"
  echo "== 收卷完成: $RD （outcome=$1）=="
  echo "轮后必做: 全池稳定确认 45 s + 冷却 >=60 s 再开下一轮；E1-C/D 核对 ufw 规则已恢复。"
}
########## 轮前检查 ##########
mark pre_start
PRE_EPOCH=$(date +%s)
# 1) 两侧流新鲜度（末行 epoch 距 002 现在 <5 s）
NOW=$(date +%s.%N)
WE=$(rsh "$WIP" "tail -1 /tmp/e_worker_events.csv | cut -d, -f1" 2>/dev/null || echo "")
GE=$(rsh "$HEAD_IP" "tail -1 /tmp/e_gcs_events.csv | cut -d, -f2" 2>/dev/null || echo "")
for pair in "worker:$WE" "gcs:$GE"; do
  nm=${pair%%:*}; ep=${pair#*:}
  ok=$(awk -v n="$NOW" -v e="$ep" 'BEGIN{print (e!="" && n-e<5 && n-e>-5)?1:0}')
  [ "$ok" = 1 ] || { echo "[FAIL] $nm 流不新鲜（末行 epoch=$ep，now=$NOW）——先启动/修复采样器"; mark pre_fail "${nm}_stale"; finish ABORTED precheck_stream_stale; exit 4; }
done
# 2) 全池稳定：gcs 末 50 行全 OK 且 10 Alive（FORCE=1 跳过）
if [ "${FORCE:-0}" = 1 ]; then
  echo "[WARN] FORCE=1：跳过全池稳定闸门（记入 meta）"; mark pre_pool_skip FORCE
else
  rsh "$HEAD_IP" "tail -50 /tmp/e_gcs_events.csv" > "$RD/pre_gcs_tail.csv"
  if ! python3 - "$RD/pre_gcs_tail.csv" <<'PYEOF'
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
  then echo "[FAIL] 全池不稳定（见上方 python 报错）"; mark pre_fail pool_unstable; finish ABORTED precheck_pool_unstable; exit 4; fi
fi
# 3) 监督方案哈希核对
{ case "$SUP" in
  W) rsh "$WIP" "sha256sum /usr/local/bin/ray-worker-watchdog.sh; systemctl cat ray-worker.service | sha256sum; systemctl is-active ray-worker.service";;
  S) rsh "$WIP" "sha256sum /etc/systemd/system/ray-worker-baseline.service; systemctl is-active ray-worker-baseline.service; systemctl is-active ray-worker.service";;
  NA) echo "supervisor=NA 跳过哈希核对";;
  esac; } > "$RD/pre_supervisor.txt" 2>&1
if [ "$SUP" = W ]; then
  grep -q "$WD_SHA" "$RD/pre_supervisor.txt" && grep -q "$UNIT_SHA" "$RD/pre_supervisor.txt" && grep -qx active "$RD/pre_supervisor.txt" || { echo "[FAIL] W 组哈希/active 核对不符，见 pre_supervisor.txt"; mark pre_fail hash_W; finish ABORTED precheck_hash_W; exit 4; }
elif [ "$SUP" = S ]; then
  grep -q "$BASE_SHA" "$RD/pre_supervisor.txt" && [ "$(grep -cx active "$RD/pre_supervisor.txt")" = 1 ] && grep -qx inactive "$RD/pre_supervisor.txt" || { echo "[FAIL] S 组核对不符（须 baseline active 且 ray-worker inactive），见 pre_supervisor.txt"; mark pre_fail hash_S; finish ABORTED precheck_hash_S; exit 4; }
fi
# 4) 注入前基线存档
rsh "$WIP" "pgrep -x raylet | tr '\n' '|'" > "$RD/pre_raylet.txt" 2>&1
rsudo "$WIP" "sudo ufw status numbered; echo ---verbose---; sudo ufw status verbose" 2>&1 | tr -d '\r' > "$RD/pre_ufw.txt"
rsh "$HEAD_IP" "readlink /tmp/ray/session_latest" > "$RD/pre_head_session.txt" 2>&1
mark pre_done

########## 注入 ##########
mark inject_send
case "$EXP:$COND" in
E1:A)
  rsudo "$WIP" "$(rmark inject); sudo ufw reload; $(rmark inject_ack)" 2>&1 | tee -a "$PHASES" ;;
E1:B)
  rsudo "$WIP" "$(rmark inject); sudo systemctl restart ray-worker.service; $(rmark inject_ack)" 2>&1 | tee -a "$PHASES" ;;
E1:C)
  rsudo "$WIP" "sudo ufw logging medium; echo ---ss-pre---; ss -tnp state established; $(rmark inject); sudo ufw delete allow from 192.168.2.0/24; $(rmark inject_ack); echo ---ss-post---; ss -tnp state established" 2>&1 | tee -a "$PHASES" ;;
E1:D)
  rsudo "$WIP" "sudo ufw logging medium; sudo ufw delete allow from 192.168.2.0/24; $(rmark policy_delete); $(rmark inject); sudo systemctl restart ray-worker.service; $(rmark inject_ack)" 2>&1 | tee -a "$PHASES" ;;
E2-T3:T3)
  rsh "$WIP" "$(rmark inject); pkill -9 -x raylet; echo pkill_rc=\$?; $(rmark inject_ack)" 2>&1 | tee -a "$PHASES" ;;
E2-head:HEAD)
  rsudo "$HEAD_IP" "echo PRE_SESSION=\$(readlink /tmp/ray/session_latest); $(rmark inject); sudo systemctl restart ray-head.service; $(rmark inject_ack); echo POST_SESSION=\$(readlink /tmp/ray/session_latest)" 2>&1 | tee -a "$PHASES"
  rsh "$HEAD_IP" "readlink /tmp/ray/session_latest" > "$RD/post_head_session.txt" 2>&1 ;;
E3:*)
  T0LBL=stop_ack
  rsudo "$HEAD_IP" "$(rmark inject); sudo systemctl stop ray-head.service; $(rmark stop_ack)" 2>&1 | tee -a "$PHASES"
  mark stop_local "nominal_down=${COND}s"
  sleep_int "$COND"
  # 无论是否中止，E3 都必须把 head 拉起来（中止路径同样走此批）
  rsudo "$HEAD_IP" "$(rmark start_send); sudo systemctl start ray-head.service; $(rmark start_ack)" 2>&1 | tee -a "$PHASES" ;;
esac
mark inject_done
########## 观察窗（纯 sleep，不轮询；trap INT 可即时中止） ##########
release_done=0
if [ "$EXP" = E1 ]; then
  sleep_int "$E1_OBS"
  if [ "$COND" = C ] || [ "$COND" = D ]; then
    # 窗末解除限制（中止路径也必须恢复规则 + logging low）
    mark release_send
    rsudo "$WIP" "$(rmark release); sudo ufw allow from 192.168.2.0/24; sudo ufw logging low; sudo ufw status numbered; $(rmark release_ack)" 2>&1 | tee -a "$PHASES"
    release_done=1
    sleep_int "$E1_RECOBS"
  fi
else
  sleep_int "$E2_OBS"
fi
# 中止兜底：C/D 若尚未走解除批（注入后立刻 Ctrl-C），此处补恢复
if [ "$ABORTED" = 1 ] && [ "$EXP" = E1 ] && { [ "$COND" = C ] || [ "$COND" = D ]; } && [ "$release_done" = 0 ]; then
  mark release_send abort_recovery
  rsudo "$WIP" "$(rmark release); sudo ufw allow from 192.168.2.0/24; sudo ufw logging low; sudo ufw status numbered; $(rmark release_ack)" 2>&1 | tee -a "$PHASES"
fi
mark obs_done

########## 收卷（原始流零改动拉回；缺失记 MISSING） ##########
mark collect_start
if [ "$EXP" != E3 ]; then
  pull "$WIP" /tmp/e_worker_events.csv worker_events.csv
  pull "$WIP" /tmp/ray-watchdog.log ray-watchdog.log
fi
pull "$HEAD_IP" /tmp/e_gcs_events.csv gcs_events.csv
if [ "$EXP" = E1 ]; then
  rsh "$HEAD_IP" "tail -c 2097152 /tmp/ray/session_latest/logs/gcs_server.err" > "$RD/gcs_server.err.tail" 2>&1 && echo "OK gcs_server.err.tail" >> "$MANIFEST" || echo "MISSING gcs_server.err.tail" >> "$MANIFEST"
  rsh "$HEAD_IP" "tail -c 2097152 /tmp/ray/session_latest/logs/gcs_server.out" > "$RD/gcs_server.out.tail" 2>&1 && echo "OK gcs_server.out.tail" >> "$MANIFEST" || echo "MISSING gcs_server.out.tail" >> "$MANIFEST"
fi
if [ "$EXP" = E2-T3 ] && [ "$SUP" = S ]; then
  rsudo "$WIP" "sudo journalctl -u ray-worker-baseline -o short-iso --since @${PRE_EPOCH} --no-pager" 2>&1 | tr -d '\r' > "$RD/journal_baseline.txt"
  echo "OK journal_baseline.txt（sudo 回执见文件头）" >> "$MANIFEST"
fi
if [ "$EXP" = E2-head ] || [ "$EXP" = E3 ]; then
  rsudo "$HEAD_IP" "sudo journalctl -u ray-head -o short-iso --since @${PRE_EPOCH} --no-pager" 2>&1 | tr -d '\r' > "$RD/journal_head.txt"
  echo "OK journal_head.txt（sudo 回执见文件头）" >> "$MANIFEST"
  pull "$HEAD_IP" /tmp/e_gcs_loop.out gcs_loop.out
fi
if [ "$EXP" = E3 ]; then
  for i in 12 13 14 15 16 17 18 19 20; do
    mkdir -p "$RD/w$i"
    ( cd "$RD" && pull "192.168.2.$i" /tmp/e_worker_events.csv "w$i/worker_events.csv" && pull "192.168.2.$i" /tmp/ray-watchdog.log "w$i/ray-watchdog.log" )
    rsh "192.168.2.$i" "date +%s.%N; pgrep -x raylet | tr '\n' '|'; echo; systemctl is-active ray-worker.service; readlink /tmp/ray/session_latest" > "$RD/w$i/identity.txt" 2>&1 && echo "OK w$i/identity.txt" >> "$MANIFEST" || echo "MISSING w$i/identity.txt" >> "$MANIFEST"
  done
fi
mark collect_done

if [ "$ABORTED" = 1 ]; then finish ABORTED ctrl_c; exit 130; fi
finish COLLECTED none
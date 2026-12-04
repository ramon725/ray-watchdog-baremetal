#!/bin/bash
# CC 补充实验 · worker 本机采样器（SOP 附录 A.1，1 s 节拍，本机事件不经 ssh 轮询）
# 运行位置：受测 worker 本机（W-A=.20 / W-B=.19）。需读内核日志，故以 sudo 运行：
#   sudo bash worker_sampler.sh [输出CSV路径]
# 停止：sudo pkill -f '[w]orker_sampler.sh'
# 默认输出 /tmp/e_worker_events.csv（累积追加、跨轮连续；离线按 run_round 的 marks 切片）
# 行: epoch,iso_utc,raylet_pids,ray_start_count,wd_loop_count,ufw_block_count
#   raylet_pids   : 当前 raylet PID，'|' 分隔（空=无）
#   ray_start_count: 命令行含 "ray start" 的进程数
#   wd_loop_count : watchdog 日志中 'loop:' 累计行数（判决计数，离线取增量）
#   ufw_block_count: 自采样器启动以来内核 'UFW BLOCK' 累计条数（cursor 增量累加，E1 用）
# 预试核实点：WLOG 路径与 'loop:' 关键字、'ray start' 匹配模式、UFW BLOCK 读取方式、采样开销。
set -u
OUT="${1:-/tmp/e_worker_events.csv}"
WLOG="${WLOG:-/tmp/ray-watchdog.log}"
CUR="$(mktemp /tmp/e_ufw_cursor.XXXXXX)"
UB=0

[ -f "$WLOG" ] || echo "WARN: watchdog 日志不存在: $WLOG（wd_loop_count 将记 0，预试须核实路径）" >&2
# 初始化 journal cursor 到最新，避免把历史 UFW BLOCK 计入累计
journalctl -k -n 1 --cursor-file="$CUR" --no-pager >/dev/null 2>&1 || true
if [ ! -s "$OUT" ]; then
  echo "epoch,iso_utc,raylet_pids,ray_start_count,wd_loop_count,ufw_block_count" > "$OUT"
fi

while true; do
  E=$(date +%s.%N)
  ISO=$(date -u +%Y-%m-%dT%H:%M:%S%z)
  PIDS=$(pgrep -x raylet | tr '\n' '|')
  RS=$(pgrep -fc "ray start" 2>/dev/null || true); RS=${RS:-0}
  LC=$(grep -c 'loop:' "$WLOG" 2>/dev/null || true); LC=${LC:-0}
  NEW=$(journalctl -k --cursor-file="$CUR" -o cat --no-pager 2>/dev/null | grep -c 'UFW BLOCK' || true)
  NEW=${NEW:-0}
  UB=$((UB + NEW))
  echo "$E,$ISO,$PIDS,$RS,$LC,$UB" >> "$OUT"
  sleep 1
done
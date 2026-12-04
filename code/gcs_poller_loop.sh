#!/bin/bash
# CC 补充实验 · gcs_poller 守护（外层 bash 循环；内层 python 退出即 1 s 后拉起）
# 背景：P-0 head restart 预试实测 gcs_poller.py 随 head 重启死亡不自愈（负结果，见冻结记录附录 B）。
# 运行位置：head(.11)：
#   nohup bash gcs_poller_loop.sh </dev/null >/tmp/e_gcs_loop.out 2>&1 &
# 停止：pkill -f gcs_poller_loop.sh; pkill -f '[g]cs_poller.py'
# 输出：数据流仍由内层写 /tmp/e_gcs_events.csv（累积追加，跨重启连续）；
#       守护自身仅在 /tmp/e_gcs_loop.out 记 loop: 行（epoch + 退出码），不污染 CSV。
# head 停机段（E3）：内层 ray.init 失败会写 INIT_FAIL 行（5 s 重试），流不中断；
#       若内层进程直接死亡，由本守护拉起，缺口段由离线分析按 OBS_MISSING 判。
PY="$HOME/ray-cluster/.venv/bin/python"
DIR="$(cd "$(dirname "$0")" && pwd)"
OUT="${1:-/tmp/e_gcs_events.csv}"
# fail-fast：GCS 不可达时 ray.init ~5s 快速失败→逐秒写 UNREACHABLE/INIT_FAIL，消除长停机档
# ray.init 阻塞 121s 无行空洞（P0-E3-01 负结果修复）。C++ RAY_CONFIG，_raylet.so 核实 env 名有效。
export RAY_gcs_rpc_server_reconnect_timeout_s="${GCS_RECONNECT_TIMEOUT:-5}"
while true; do
  echo "$(date +%s.%N) loop: start gcs_poller.py out=$OUT"
  "$PY" "$DIR/gcs_poller.py" "$OUT"
  rc=$?
  echo "$(date +%s.%N) loop: gcs_poller.py exited rc=$rc; restart in 1s"
  sleep 1
done
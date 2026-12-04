#!/bin/bash
# CC 补充实验 · 增量打包器 pack_incremental.sh（执行宿主=002/.12）
# 2026-11-27 提速条款 B/C（冻结记录附录 C）；不改 run_round.sh 收卷产物，只改 002->Windows 传输内容。
# 用法: bash pack_incremental.sh <轮目录相对 data/>...   例: E1/WB-b1/E1-WB-b1-C
# env: FULL=1 强制全量（Windows 侧哈希链断裂时的恢复路径）
# 输出: /tmp/batch-<首run>-<末run>.tar.xz（无 xz 则 .tar.gz）+ sha256 + 字节数
# 原理: 累积流只追加。对每个累积文件，取 data/ 内同源最新历史快照为前缀，
#       打包时现场核前缀 sha256（head -c），一致则 tar 内只放增量段 <file>.seg；
#       前缀不符/无历史/FULL=1 自动回退全量。transfer_manifest.tsv 记录
#       offset/前缀哈希/段哈希/全量哈希，Windows 侧 unpack_incremental.py 哈希链核验。
set -u
ROOT="$HOME/cc-exp-20261122"
DATA="$ROOT/data"
[ $# -ge 1 ] || { echo "用法: bash pack_incremental.sh <轮目录相对 data/>..."; exit 2; }
STAGE=$(mktemp -d /tmp/ccpack.XXXXXX) || exit 2
trap 'rm -rf "$STAGE"' EXIT
MAN="$STAGE/transfer_manifest.tsv"
printf 'round\tfile\tsrckey\tmode\toffset\tprev_sha256\tseg_sha256\tfull_sha256\tsize\n' > "$MAN"
declare -A PRIOR

sha(){ sha256sum "$1" | cut -d' ' -f1; }
key_of(){ # key_of <轮目录绝对> <相对路径> -> srckey（非累积文件回空）
  local d="$1" f="$2" wip i
  wip=$(awk -F= '$1=="worker_ip"{print $2}' "$d/run_meta.txt" 2>/dev/null)
  case "$f" in
    gcs_events.csv) echo "192.168.2.11:/tmp/e_gcs_events.csv";;
    gcs_loop.out)   echo "192.168.2.11:/tmp/e_gcs_loop.out";;
    worker_events.csv)  [ -n "$wip" ] && echo "$wip:/tmp/e_worker_events.csv";;
    ray-watchdog.log)   [ -n "$wip" ] && echo "$wip:/tmp/ray-watchdog.log";;
    w*/worker_events.csv) i=${f%%/*}; i=${i#w}; echo "192.168.2.$i:/tmp/e_worker_events.csv";;
    w*/ray-watchdog.log)  i=${f%%/*}; i=${i#w}; echo "192.168.2.$i:/tmp/ray-watchdog.log";;
    *) ;;
  esac
}

# 索引历史快照（排除本批目录）：每源取 mtime 最新者；P0 预试目录同样可作前缀
THIS_LIST=" $* "
while IFS= read -r d; do
  rel=${d#"$DATA"/}
  case "$THIS_LIST" in *" $rel "*) continue;; esac
  [ -f "$d/run_meta.txt" ] || continue
  while IFS= read -r f; do
    fr=${f#"$d"/}
    k=$(key_of "$d" "$fr"); [ -n "$k" ] || continue
    if [ -z "${PRIOR[$k]:-}" ] || [ "$f" -nt "${PRIOR[$k]}" ]; then PRIOR[$k]=$f; fi
  done < <(find "$d" -type f \( -name 'gcs_events.csv' -o -name 'gcs_loop.out' -o -name 'worker_events.csv' -o -name 'ray-watchdog.log' \))
done < <(find "$DATA" -mindepth 3 -maxdepth 3 -type d 2>/dev/null)

FIRST=""; LAST=""
for rel in "$@"; do
  d="$DATA/$rel"
  [ -d "$d" ] || { echo "轮目录不存在: $d"; exit 2; }
  run=${rel##*/}; [ -n "$FIRST" ] || FIRST=$run; LAST=$run
  mkdir -p "$STAGE/$rel"
  while IFS= read -r f; do
    fr=${f#"$d"/}
    mkdir -p "$STAGE/$rel/$(dirname "$fr")"
    k=$(key_of "$d" "$fr")
    if [ -z "$k" ]; then cp -p "$f" "$STAGE/$rel/$fr"; continue; fi
    ns=$(stat -c%s "$f"); fs=$(sha "$f")
    p="${PRIOR[$k]:-}"
    mode=full; off=0; ps=-; ss=-
    if [ "${FULL:-0}" != 1 ] && [ -n "$p" ]; then
      os=$(stat -c%s "$p")
      if [ "$ns" -ge "$os" ]; then
        psha=$(sha "$p")
        if [ "$(head -c "$os" "$f" | sha256sum | cut -d' ' -f1)" = "$psha" ]; then
          mode=seg; off=$os; ps=$psha
          tail -c +$((os+1)) "$f" > "$STAGE/$rel/$fr.seg"
          ss=$(sha "$STAGE/$rel/$fr.seg")
        else
          echo "[WARN] 前缀不符，回退全量: $rel/$fr (key=$k)"
        fi
      fi
    fi
    if [ "$mode" = full ]; then cp -p "$f" "$STAGE/$rel/$fr"; fi
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$rel" "$fr" "$k" "$mode" "$off" "$ps" "$ss" "$fs" "$ns" >> "$MAN"
    PRIOR[$k]=$f
    echo "PACK $rel/$fr mode=$mode offset=$off size=$ns"
  done < <(find "$d" -type f | sort)
done

NAME="batch-${FIRST}-${LAST}"
if command -v xz >/dev/null 2>&1; then
  XZ_OPT=-3 tar -C "$STAGE" -cJf "/tmp/$NAME.tar.xz" . || exit 3
  OUT="/tmp/$NAME.tar.xz"
else
  tar -C "$STAGE" -czf "/tmp/$NAME.tar.gz" . || exit 3
  OUT="/tmp/$NAME.tar.gz"
fi
echo "== PACK 完成 $OUT =="
awk -F'\t' 'NR>1{c[$4]++} END{for(k in c) print "MODE",k,c[k]}' "$MAN"
sha256sum "$OUT"
ls -l "$OUT"

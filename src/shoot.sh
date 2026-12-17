#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
if (( $# == 0 )); then
   echo '请以单独的十进制参数指定机位，例如 bash src/shoot.sh 60 184 311' >&2
   exit 2
fi
export OUT=${OUT:-preview}
blender=${BLENDER:-blender}
mkdir -p "$OUT" logs
model=${MODEL:-delivery/NEU-Hunnan-07R.blend}
tag=${TAG:-${OUT##*/}}
read -ra dev <<< "${GPUS:-0}"
declare -A list=()
cnt=0
for shot in "$@"; do
   g=${dev[$((cnt%${#dev[@]}))]}
   list[$g]="${list[$g]-} $shot"
   cnt=$((cnt+1))
done
pids=()
for g in "${dev[@]}"; do
   [ -n "${list[$g]:-}" ] || continue
   echo "gpu-$g${list[$g]}"
   GPU=$g CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=$g "$blender" -b "$model" --disable-autoexec -t 17 --python-exit-code 1 -P src/render.py -- ${list[$g]} > "logs/$tag-$g.log" 2>&1 &
   pids+=("$!")
done
rc=0
for p in "${pids[@]}"; do wait "$p" || rc=1; done
echo "COMPLETE $rc"
exit "$rc"

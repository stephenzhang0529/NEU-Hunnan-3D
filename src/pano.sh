#!/usr/bin/env bash
# Run from an already validated model. One Blender process per enabled GPU.
set -euo pipefail
cd "$(dirname "$0")/.."
export OUT=${OUT:-raw/panoramas}
mkdir -p "$OUT" logs
model=${MODEL:-delivery/NEU-Hunnan-07R.blend}
blender=${BLENDER:-blender}
tag=${TAG:-${OUT##*/}}
if [[ ! -s "$model" || ! -e info/lookouts7.json ]]; then
 echo '缺少工程或全景坐标' >&2
 exit 1
fi
if [[ "${1:-}" == survey ]]; then
 PANO_SURVEY=1 "$blender" -b "$model" --disable-autoexec -t "${THREADS:-14}" --python-exit-code 1 -P src/panoramas.py
 exit 0
fi
if [[ ! -e info/lookout-floors.json ]]; then
 echo '请先运行 bash src/pano.sh survey 检查实际地面标高' >&2
 exit 2
fi
read -ra dev <<< "${GPUS:-0}"
declare -A list=()
cnt=0
if (( $# == 0 )); then set -- {1..42}; fi
for shot in "$@"; do
 g=${dev[$((cnt%${#dev[@]}))]}
 list[$g]="${list[$g]-} $shot"
 cnt=$((cnt+1))
done
pids=()
for g in "${dev[@]}"; do
 [ -n "${list[$g]:-}" ] || continue
 echo "worker-$g${list[$g]}"
 GPU=$g CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=$g "$blender" -b "$model" --disable-autoexec -t "${THREADS:-17}" --python-exit-code 1 -P src/panoramas.py -- ${list[$g]} > "logs/$tag-$g.log" 2>&1 &
 pids+=("$!")
done
rc=0
for p in "${pids[@]}"; do wait "$p" || rc=1; done
echo "COMPLETE $rc"
exit "$rc"

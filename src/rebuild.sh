#!/usr/bin/env bash
# Linux, Blender 4.5.17 LTS. Run in a fresh copy of the rebuild directory.
set -euo pipefail
cd "$(dirname "$0")/.."
scene=delivery/NEU-Hunnan-07R.blend
base=baseline.blend
blender=${BLENDER:-blender}
if [[ -e "$scene" || -L "$scene" ]]; then
  printf '已存在 %s，请解压到新目录重建，已有工程未改动。\n' "$scene" >&2
  exit 2
fi
if [[ ! -s "$base" ]]; then
  echo '缺少 baseline.blend，请从项目根目录运行 bash build.sh 下载底模并重建。' >&2
  exit 2
fi
case "$(sha256sum "$base" | cut -d' ' -f1)" in
  c4da11c0c7ae892068db81826d0b17738d7eb8390400e2e9c17161c8e250b528|02f14277d5225c7c9044e3738b1b28d1153a0fa2870b64d0f60cd8bdbf0f41f6) ;;
  *) echo '底模校验失败。请保留自己的文件，并在新目录中运行 bash build.sh。' >&2; exit 2 ;;
esac
mkdir -p logs delivery
unset PARTS FAST
export SAVE="$scene"
# Send Blender's output to the terminal as well as to the log. pipefail propagates build errors.
"$blender" -b "$base" --disable-autoexec -t "${THREADS:-20}" --python-exit-code 1 -P src/build.py 2>&1 | tee logs/rebuild.log
test -s "$scene"
sha256sum "$scene" > info/NEU-Hunnan-07R.sha256
echo '已创建新工程。运行 bash src/validate.sh 可重新加载并复核。'

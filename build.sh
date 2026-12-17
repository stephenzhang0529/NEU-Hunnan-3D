#!/usr/bin/env bash
# Rebuild the 07R campus from the public 46-camera scene.
set -euo pipefail
cd "$(dirname "$0")"
if [[ -e delivery/NEU-Hunnan-07R.blend || -L delivery/NEU-Hunnan-07R.blend ]]; then
  echo 'Output already exists. Use a fresh directory to protect your changes.' >&2
  exit 2
fi
export BLENDER="${BLENDER:-blender}"
command -v "$BLENDER" >/dev/null || { echo 'Set BLENDER to the Blender 4.5 LTS executable.' >&2; exit 2; }
if [[ ! -e baseline.blend && ! -L baseline.blend ]]; then
  tmp=$(mktemp ./baseline.XXXXXXXX)
  trap 'rm -f -- "$tmp"' EXIT
  curl -fL --retry 3 --proto '=https' -o "$tmp" \
    'https://github.com/stephenzhang0529/NEU-Hunnan-3D/releases/download/v1.0.0/NEU-Hunnan.blend'
  echo "c4da11c0c7ae892068db81826d0b17738d7eb8390400e2e9c17161c8e250b528  $tmp" | sha256sum -c -
  ln "$tmp" baseline.blend
fi
bash src/rebuild.sh

#!/usr/bin/env bash
# Generate a clean working tree and keep the sources read-only.
set -euo pipefail
cd "$(dirname "$0")"
blender="$(command -v "${BLENDER:-blender}")" || { echo 'Install Blender 4.5 LTS or set BLENDER to its absolute path.' >&2; exit 1; }
blender="$(realpath "$blender")"
mkdir -p build
work="$(mktemp -d "$PWD/build/campus.XXXXXX")"
echo "Working directory: $work"
mkdir "$work/base"
cp src/*.py src/*.txt src/Han.ttf "$work/"
cp src/base/*.py src/base/CREDITS.txt src/base/ways.json "$work/base/"
cp LICENSE CREDITS.txt "$work/"
python3 src/base/assets.py
ln -s "$PWD/src/base/assets" "$work/base/assets"
cd "$work"
unset BASE DRAFT QUICK DETAIL RELIEF
run_blender() {
    "$blender" --background --factory-startup --disable-autoexec "$@"
}
# Pass exit-code settings before -P, since Blender processes flags in order.
stage() {
    local script="$1"
    shift
    run_blender "$@" --python-exit-code 1 -P "$script.py" > "$script.log" 2>&1 || { tail -35 "$script.log" >&2; exit 1; }
    echo "Completed $script"
}
(cd base && stage build)
stage library base/NEU-Hunnan.blend
mv NEU-Hunnan.blend interior.blend
stage upgrade interior.blend
stage audit NEU-Hunnan.blend
for task in isolate stand_only lab_only pair; do
    stage "$task" NEU-Hunnan.blend
done
echo "Campus and standalone buildings are in $work"

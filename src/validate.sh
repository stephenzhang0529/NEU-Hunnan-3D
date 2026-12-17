#!/usr/bin/env bash
# Run from the root of the source tree after building the project.
set -euo pipefail
cd "$(dirname "$0")/.."
mode=both
case "${1:-}" in
  --blender-only) mode=blender; shift ;;
  --reports-only) mode=reports; shift ;;
esac
model=${1:-delivery/NEU-Hunnan-07R.blend}
tag=$(basename "$model" .blend)
if [[ ( "$mode" != reports && ! -s "$model" ) || ! -s "info/$tag-build.json" ]]; then
  printf '缺少工程或构建记录，请先运行 src/build.py\n' >&2
  exit 2
fi
mkdir -p logs
py=${PYTHON:-python3}
blender=${BLENDER:-blender}
if [[ "$mode" != reports ]]; then
base=("$blender" -b "$model" --disable-autoexec -t "${THREADS:-16}" --python-exit-code 1)
"${base[@]}" -P src/check_class.py -P src/entries.py -P src/inspect_build.py -P src/test_pavilions.py -P src/verify_routes.py -P src/inspect_grade.py -P src/read_views.py -P src/check_finishes.py -P src/check_labs.py > "logs/$tag-qc.log" 2>&1
"${base[@]}" -P src/check_streets.py -P src/stem_slices.py -P src/wall_sections.py -P src/gate_tests.py -P src/check_package.py -P src/check_frontage.py -P src/check_cars.py > "logs/$tag-audit.log" 2>&1
fi
if [[ "$mode" == blender ]]; then exit 0; fi
for check in check_trees check_sections route_overlap check_clearance
do
  "$py" "src/$check.py" "$tag"
done
"$py" atlas/surface_plan.py "$tag"
"$py" atlas/check_model.py "$tag"

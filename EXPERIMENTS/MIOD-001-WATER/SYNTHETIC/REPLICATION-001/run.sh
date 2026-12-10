#!/bin/sh
set -eu
HERE="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
SYNTHETIC="$(CDPATH= cd -- "$HERE/.." && pwd)"
cd "$HERE"
mkdir -p results

if [ "${UPDATE_MANIFEST:-0}" = "1" ]; then
  (cd "$SYNTHETIC" && sha256sum miod_synthetic.py pilot_summary.json test_miod_synthetic.py) > "$HERE/MANIFEST.sha256"
else
  if grep -q 'PENDING' "$HERE/MANIFEST.sha256" 2>/dev/null; then
    echo "MANIFEST.sha256 is a bootstrap placeholder. Run once with UPDATE_MANIFEST=1 sh ./run.sh, review and commit the generated hashes." >&2
    exit 2
  fi
  (cd "$SYNTHETIC" && sha256sum --check "$HERE/MANIFEST.sha256")
fi

cp "$SYNTHETIC/miod_synthetic.py" "$HERE/"
cp "$SYNTHETIC/test_miod_synthetic.py" "$HERE/"
python -m unittest -v
python miod_synthetic.py --n 250 --replicates 200 --calibration-replicates 200 --seed 20261125 --outdir results
python compare_results.py --reference "$SYNTHETIC/pilot_summary.json" --actual results/summary.json --output diff_report.md

#!/bin/sh
set -eu
HERE="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
SYNTHETIC="$(CDPATH= cd -- "$HERE/.." && pwd)"
cd "$HERE"
mkdir -p results

if grep -q 'PENDING' "$HERE/MANIFEST.sha256" 2>/dev/null; then
  echo "MANIFEST.sha256 is not initialized; refusing to run." >&2
  exit 2
fi
(cd "$SYNTHETIC" && sha256sum --check "$HERE/MANIFEST.sha256")

PARAMS="$(python - "$HERE/seeds.json" <<'PY'
import json
import sys

with open(sys.argv[1], encoding="utf-8") as stream:
    config = json.load(stream)
reference = config["reference"]
run = config["replication_001"]
expected = {
    "n": reference["n"],
    "evaluation_replicates": reference["evaluation_replicates"],
    "calibration_replicates": reference["calibration_replicates"],
    "seed": reference["source_seed"],
}
for key, value in expected.items():
    if run[key] != value:
        raise SystemExit(
            f"seeds.json mismatch for {key}: reference={value}, run={run[key]}"
        )
print(run["n"], run["evaluation_replicates"],
      run["calibration_replicates"], run["seed"])
PY
)"
set -- $PARAMS
if [ "$#" -ne 4 ]; then
  echo "Could not parse exactly four run parameters from seeds.json." >&2
  exit 2
fi
N="$1"
REPLICATES="$2"
CALIBRATION_REPLICATES="$3"
SEED="$4"

cp "$SYNTHETIC/miod_synthetic.py" "$HERE/"
cp "$SYNTHETIC/test_miod_synthetic.py" "$HERE/"
python -m unittest -v
python miod_synthetic.py --n "$N" --replicates "$REPLICATES" \
  --calibration-replicates "$CALIBRATION_REPLICATES" --seed "$SEED" \
  --outdir results
python compare_results.py --reference "$SYNTHETIC/pilot_summary.json" \
  --actual results/summary.json --output diff_report.md

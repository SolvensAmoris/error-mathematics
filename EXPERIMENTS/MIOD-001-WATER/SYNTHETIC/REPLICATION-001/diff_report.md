# Coverage-aware comparison summary

**Verdict:** `REPRODUCIBLE`  
**Checks passed:** **51/51**  
**Reference scalar leaves:** 45  
**Mapped reference leaves:** 44  
**Intentionally excluded:** 1  
**Unmapped / unclassified:** 0

## Explicit exclusion

- `interpretation`: narrative interpretation is not compared as a scalar. Its scientific scope requires textual review.

## Comparison scope

The comparator checked the reference status, four execution parameters, C0/C1/C2 sample counts and aggregate detections, Cnull sample count/false positives/FPR, C3 noise sensitivity rates, C4-C6 detection rates, calibration thresholds, and all global classifier counts and rates.

Some reference leaves map to multiple checks: the aggregate C0/C1/C2 sample count is checked against each of three observed conditions; Cnull FPR is checked for both indicators; each C3 reference rate is checked for both indicators.

The complete 51-row comparison table and generated `summary.json` / `replicate_results.csv` are preserved in the [GitHub Actions artifact](https://github.com/SolvensAmoris/error-mathematics/actions/runs/48825557587/artifacts/16544746899). Artifact SHA-256: `4fd7f7d792eed616a7a4e5c42ff8c4b86d95141447ff73419406e99876e08e99`. Expires 2027-01-10 16:30:01 UTC.

This is reproducibility of the checked-in synthetic artifact under the declared source, seed, environment, and tolerances. It is not independent replication, physical evidence, or support for identity/continuity claims.

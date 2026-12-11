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

The complete 51-row comparison table and generated `summary.json` / `replicate_results.csv` are preserved in the [GitHub Actions artifact](https://github.com/SolvensAmoris/error-mathematics/actions/runs/48825320620/artifacts/16544996438). Artifact SHA-256: `d007964e7d45297872be9985cf02580653204173c86fc5f1a9752f1a1e6615d6`. Expires 2027-01-10 16:28:46 UTC.

This is reproducibility of the checked-in synthetic artifact under the declared source, seed, environment, and tolerances. It is not independent replication, physical evidence, or support for identity/continuity claims.

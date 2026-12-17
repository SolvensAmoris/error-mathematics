# Reference comparison and coverage audit

**Verdict:** `REPRODUCIBLE`
**Checks passed:** 51/51
**Reference scalar leaves:** 45
**Mapped reference leaves:** 44
**Intentionally excluded leaves:** 1
**Unmapped / unclassified leaves:** 0
**Rate tolerance:** ±0.005 absolute (±0.5 percentage points).
**Count and parameter tolerance:** exact equality.
**Threshold tolerance:** absolute difference ≤ 1e-12.

## Intentionally excluded reference fields

- `interpretation`: Narrative interpretation is not compared as a scalar. Its scientific scope must be reviewed textually.

## Unmapped / unclassified reference fields

None.

## Field-by-field comparisons

| Check | Reference field | Expected | Observed | Difference | Result | Type |
|---|---|---:|---:|---:|---|---|
| `status` | `status` | SOLO_EVALUACION_DE_INDICADORES_SINTETICOS | SOLO_EVALUACION_DE_INDICADORES_SINTETICOS | n/a | PASS | exact text |
| `parameters.n` | `parameters.n` | 250 | 250 | 0 | PASS | parameter |
| `parameters.evaluation_replicates` | `parameters.evaluation_replicates` | 200 | 200 | 0 | PASS | parameter |
| `parameters.calibration_replicates` | `parameters.calibration_replicates` | 200 | 200 | 0 | PASS | parameter |
| `parameters.seed` | `parameters.seed` | 20261125 | 20261125 | 0 | PASS | parameter |
| `thresholds.C3.pearson` | `thresholds.C3.pearson` | 0.0423393993443 | 0.0423393993443 | 0 | PASS | absolute threshold |
| `thresholds.C3.dcor` | `thresholds.C3.dcor` | 0.0496989963642 | 0.0496989963642 | 2.22044604925e-16 | PASS | absolute threshold |
| `thresholds.C4.pearson` | `thresholds.C4.pearson` | 0.0379617193209 | 0.0379617193209 | 0 | PASS | absolute threshold |
| `thresholds.C4.dcor` | `thresholds.C4.dcor` | 0.0475944668534 | 0.0475944668534 | 0 | PASS | absolute threshold |
| `thresholds.C5.pearson` | `thresholds.C5.pearson` | 0.0400979409908 | 0.0400979409908 | 0 | PASS | absolute threshold |
| `thresholds.C5.dcor` | `thresholds.C5.dcor` | 0.0470475207834 | 0.0470475207834 | 0 | PASS | absolute threshold |
| `thresholds.C6.pearson` | `thresholds.C6.pearson` | 0.207476443594 | 0.207476443594 | 0 | PASS | absolute threshold |
| `thresholds.C6.dcor` | `thresholds.C6.dcor` | 0.0631487029099 | 0.0631487029099 | 5.55111512313e-17 | PASS | absolute threshold |
| `C0_replica.n` | `cases.C0_C1_C2.n` | 200 | 200 | 0 | PASS | count |
| `C1_shift.n` | `cases.C0_C1_C2.n` | 200 | 200 | 0 | PASS | count |
| `C2_positive_scale.n` | `cases.C0_C1_C2.n` | 200 | 200 | 0 | PASS | count |
| `cases.C0_C1_C2.pearson_detections` | `cases.C0_C1_C2.pearson_detections` | 0 | 0 | 0 | PASS | count |
| `cases.C0_C1_C2.dcor_detections` | `cases.C0_C1_C2.dcor_detections` | 0 | 0 | 0 | PASS | count |
| `Cnull.n` | `cases.Cnull.n` | 200 | 200 | 0 | PASS | count |
| `cases.Cnull.pearson_false_positives` | `cases.Cnull.pearson_false_positives` | 8 | 8 | 0 | PASS | count |
| `Cnull.pearson.FPR` | `cases.Cnull.FPR` | 0.04 | 0.04 | 0 | PASS | rate |
| `cases.Cnull.dcor_false_positives` | `cases.Cnull.dcor_false_positives` | 8 | 8 | 0 | PASS | count |
| `Cnull.dcor.FPR` | `cases.Cnull.FPR` | 0.04 | 0.04 | 0 | PASS | rate |
| `C3_noise_0.05.pearson.detection_rate` | `cases.C3_noise_detection_rates.0.05` | 0 | 0 | 0 | PASS | rate |
| `C3_noise_0.05.dcor.detection_rate` | `cases.C3_noise_detection_rates.0.05` | 0 | 0 | 0 | PASS | rate |
| `C3_noise_0.10.pearson.detection_rate` | `cases.C3_noise_detection_rates.0.10` | 0 | 0 | 0 | PASS | rate |
| `C3_noise_0.10.dcor.detection_rate` | `cases.C3_noise_detection_rates.0.10` | 0 | 0 | 0 | PASS | rate |
| `C3_noise_0.25.pearson.detection_rate` | `cases.C3_noise_detection_rates.0.25` | 1 | 1 | 0 | PASS | rate |
| `C3_noise_0.25.dcor.detection_rate` | `cases.C3_noise_detection_rates.0.25` | 1 | 1 | 0 | PASS | rate |
| `C3_noise_0.50.pearson.detection_rate` | `cases.C3_noise_detection_rates.0.50` | 1 | 1 | 0 | PASS | rate |
| `C3_noise_0.50.dcor.detection_rate` | `cases.C3_noise_detection_rates.0.50` | 1 | 1 | 0 | PASS | rate |
| `cases.C4_detection_rates.pearson` | `cases.C4_detection_rates.pearson` | 1 | 1 | 0 | PASS | rate |
| `cases.C4_detection_rates.dcor` | `cases.C4_detection_rates.dcor` | 1 | 1 | 0 | PASS | rate |
| `cases.C5_detection_rates.pearson` | `cases.C5_detection_rates.pearson` | 1 | 1 | 0 | PASS | rate |
| `cases.C5_detection_rates.dcor` | `cases.C5_detection_rates.dcor` | 1 | 1 | 0 | PASS | rate |
| `cases.C6_detection_rates.pearson` | `cases.C6_detection_rates.pearson` | 0.04 | 0.04 | 0 | PASS | rate |
| `cases.C6_detection_rates.dcor` | `cases.C6_detection_rates.dcor` | 0.31 | 0.31 | 0 | PASS | rate |
| `classifier_metrics.pearson.TP` | `classifier_metrics.pearson.TP` | 408 | 408 | 0 | PASS | count |
| `classifier_metrics.pearson.FN` | `classifier_metrics.pearson.FN` | 192 | 192 | 0 | PASS | count |
| `classifier_metrics.pearson.FP` | `classifier_metrics.pearson.FP` | 8 | 8 | 0 | PASS | count |
| `classifier_metrics.pearson.TN` | `classifier_metrics.pearson.TN` | 192 | 192 | 0 | PASS | count |
| `classifier_metrics.pearson.FPR` | `classifier_metrics.pearson.FPR` | 0.04 | 0.04 | 0 | PASS | rate |
| `classifier_metrics.pearson.FNR` | `classifier_metrics.pearson.FNR` | 0.32 | 0.32 | 0 | PASS | rate |
| `classifier_metrics.pearson.FDR` | `classifier_metrics.pearson.FDR` | 0.0192307692308 | 0.0192307692308 | 0 | PASS | rate |
| `classifier_metrics.dcor.TP` | `classifier_metrics.dcor.TP` | 462 | 462 | 0 | PASS | count |
| `classifier_metrics.dcor.FN` | `classifier_metrics.dcor.FN` | 138 | 138 | 0 | PASS | count |
| `classifier_metrics.dcor.FP` | `classifier_metrics.dcor.FP` | 8 | 8 | 0 | PASS | count |
| `classifier_metrics.dcor.TN` | `classifier_metrics.dcor.TN` | 192 | 192 | 0 | PASS | count |
| `classifier_metrics.dcor.FPR` | `classifier_metrics.dcor.FPR` | 0.04 | 0.04 | 0 | PASS | rate |
| `classifier_metrics.dcor.FNR` | `classifier_metrics.dcor.FNR` | 0.23 | 0.23 | 0 | PASS | rate |
| `classifier_metrics.dcor.FDR` | `classifier_metrics.dcor.FDR` | 0.0170212765957 | 0.0170212765957 | 0 | PASS | rate |

Repeated checks may map to one reference leaf when one aggregate value is compared against multiple observed conditions or indicators.
A successful result establishes reproducibility of this artifact under the declared source, seed, environment, and tolerances. It does not establish independent replication, validate the physical water protocol, or support identity/continuity claims.

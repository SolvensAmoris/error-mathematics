# Field-by-field replication comparison

**Verdict:** `REPRODUCIDO`  
**Checks passed:** 42/42  
**Rate tolerance:** ±0.005 absolute (±0.5 percentage points).  
**Count tolerance:** exact integer equality.  
**Threshold tolerance:** absolute difference ≤ 1e-12.

| Field | Reference | Replication | Difference | Result | Type |
|---|---:|---:|---:|---|---|
| `thresholds.C3.pearson` | 0.0423393993443 | 0.0423393993443 | 0 | PASS | absolute threshold |
| `thresholds.C3.dcor` | 0.0496989963642 | 0.0496989963642 | 2.22044604925e-16 | PASS | absolute threshold |
| `thresholds.C4.pearson` | 0.0379617193209 | 0.0379617193209 | 0 | PASS | absolute threshold |
| `thresholds.C4.dcor` | 0.0475944668534 | 0.0475944668534 | 0 | PASS | absolute threshold |
| `thresholds.C5.pearson` | 0.0400979409908 | 0.0400979409908 | 0 | PASS | absolute threshold |
| `thresholds.C5.dcor` | 0.0470475207834 | 0.0470475207834 | 0 | PASS | absolute threshold |
| `thresholds.C6.pearson` | 0.207476443594 | 0.207476443594 | 0 | PASS | absolute threshold |
| `thresholds.C6.dcor` | 0.0631487029099 | 0.0631487029099 | 5.55111512313e-17 | PASS | absolute threshold |
| `C0_C1_C2.pearson_detections` | 0 | 0 | 0 | PASS | count |
| `C0_C1_C2.dcor_detections` | 0 | 0 | 0 | PASS | count |
| `Cnull.pearson_false_positives` | 8 | 8 | 0 | PASS | count |
| `Cnull.pearson.FPR` | 0.04 | 0.04 | 0 | PASS | rate |
| `Cnull.dcor_false_positives` | 8 | 8 | 0 | PASS | count |
| `Cnull.dcor.FPR` | 0.04 | 0.04 | 0 | PASS | rate |
| `C3_noise_0.05.pearson.detection_rate` | 0 | 0 | 0 | PASS | rate |
| `C3_noise_0.05.dcor.detection_rate` | 0 | 0 | 0 | PASS | rate |
| `C3_noise_0.10.pearson.detection_rate` | 0 | 0 | 0 | PASS | rate |
| `C3_noise_0.10.dcor.detection_rate` | 0 | 0 | 0 | PASS | rate |
| `C3_noise_0.25.pearson.detection_rate` | 1 | 1 | 0 | PASS | rate |
| `C3_noise_0.25.dcor.detection_rate` | 1 | 1 | 0 | PASS | rate |
| `C3_noise_0.50.pearson.detection_rate` | 1 | 1 | 0 | PASS | rate |
| `C3_noise_0.50.dcor.detection_rate` | 1 | 1 | 0 | PASS | rate |
| `C4_detection_rates.pearson` | 1 | 1 | 0 | PASS | rate |
| `C4_detection_rates.dcor` | 1 | 1 | 0 | PASS | rate |
| `C5_detection_rates.pearson` | 1 | 1 | 0 | PASS | rate |
| `C5_detection_rates.dcor` | 1 | 1 | 0 | PASS | rate |
| `C6_detection_rates.pearson` | 0.04 | 0.04 | 0 | PASS | rate |
| `C6_detection_rates.dcor` | 0.31 | 0.31 | 0 | PASS | rate |
| `classifier_metrics.pearson.TP` | 408 | 408 | 0 | PASS | count |
| `classifier_metrics.pearson.FN` | 192 | 192 | 0 | PASS | count |
| `classifier_metrics.pearson.FP` | 8 | 8 | 0 | PASS | count |
| `classifier_metrics.pearson.TN` | 192 | 192 | 0 | PASS | count |
| `classifier_metrics.pearson.FPR` | 0.04 | 0.04 | 0 | PASS | rate |
| `classifier_metrics.pearson.FNR` | 0.32 | 0.32 | 0 | PASS | rate |
| `classifier_metrics.pearson.FDR` | 0.0192307692308 | 0.0192307692308 | 0 | PASS | rate |
| `classifier_metrics.dcor.TP` | 462 | 462 | 0 | PASS | count |
| `classifier_metrics.dcor.FN` | 138 | 138 | 0 | PASS | count |
| `classifier_metrics.dcor.FP` | 8 | 8 | 0 | PASS | count |
| `classifier_metrics.dcor.TN` | 192 | 192 | 0 | PASS | count |
| `classifier_metrics.dcor.FPR` | 0.04 | 0.04 | 0 | PASS | rate |
| `classifier_metrics.dcor.FNR` | 0.23 | 0.23 | 0 | PASS | rate |
| `classifier_metrics.dcor.FDR` | 0.0170212765957 | 0.0170212765957 | 0 | PASS | rate |

Missing values are failures, not silently skipped. C3 noise is a sensitivity analysis and is excluded from the global confusion metrics.

A successful synthetic replication does not validate the physical water protocol or support identity/continuity claims.

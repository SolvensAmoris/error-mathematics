# MIOD-001 adversarial scenario suite

**Status:** design catalogue; not a completed validation campaign.  
**Purpose:** predeclare situations in which a metric or analysis pipeline should be expected to fail, become unstable, or return an indeterminate result.

| Scenario | Construction / challenge | Expected diagnostic risk | Required reporting |
|---|---|---|---|
| C0 exact replica | Same sampled vectors compared with themselves | False change under deterministic identity | Zero difference within numerical tolerance |
| C1 additive shift | Add constants to input and output | Mistaking coordinate shift for structural change | Report invariance of the selected indicator, not system identity |
| C2 positive scaling | Positive rescaling of both vectors | Mistaking unit changes for reorganization | Report scale invariance and its scope |
| Cnull same-DGP resampling | Independent samples from the same generating process | False positives from sampling variability | Empirical false-positive rate with uncertainty |
| C3 graded noise | Add noise at multiple prespecified levels | Confounding measurement degradation with mechanism change | Sensitivity curve; do not label as causal change |
| C4 linear to quadratic | Change generating relation | Metric-specific sensitivity and calibration dependence | Detection and miss rates for each metric |
| C5 dependence to independence | Replace dependent output with independent output | Sensitivity to loss of dependence | Detection and false-positive rates |
| C6 quadratic to quartic | Change nonlinear mechanism while scalar indicators may remain similar | False negatives despite a changed mechanism | Compare full distributions/structure, not only scalar summaries |
| C7 heteroskedastic noise | Noise variance depends on input | Spurious structural signal or unstable thresholds | Stratified residual and calibration diagnostics |
| C8 mixture / regime switch | Two regimes with different mechanisms are pooled | Aggregate metric masks local changes | Report regime-specific and aggregate results |
| C9 temporal reordering | Preserve marginal values while changing sequence order | Static summaries ignore trajectory | Include sequence-sensitive statistics and preregistered windows |
| C10 sensor drift | Slowly shift measurement scale or offset | Drift misclassified as recovery or treatment effect | Independent calibration and drift control |
| C11 missing-not-at-random | Measurement loss depends on system state | Biased complete-case analysis | Missingness mechanism and sensitivity analysis |

C7-C11 are proposed adversarial scenarios, not executed results. Their parameterization and acceptance criteria must be specified before they are used as confirmatory tests.

## Reporting rule

Report every preregistered scenario, including failures and inconclusive outcomes. Do not select only scenarios where an indicator performs well. Distinguish false-positive rate, false-negative rate, sensitivity, precision, and uncertainty. A threshold calibrated on one generating process is not automatically valid for another.

# MIOD-001 operationalization assessment

**Version:** 0.1  
**Date:** 2026-12-10  
**Status:** LIMITATION NOTE; no physical thresholds derived.

## Finding

The current MIOD-001 v0.1 protocol identifies candidate observables and confounders, but it does not specify a physical sensor, measurement unit, sampling window, primary endpoint, calibration procedure, minimum effect of interest, or variance estimate. The synthetic MIOD-001 pilot does not measure water and cannot supply these physical quantities.

Consequently, the available material does **not** justify numeric acceptance thresholds, a power calculation, or a confirmatory sample size. Inventing values such as a universal percentage return to baseline or a fixed number of windows would convert missing information into arbitrary protocol authority.

## Required inputs before operational thresholds can be set

1. Select at most two primary observables and identify the actual sensor/instrument for each.
2. State units, acquisition rate, spatial position, measurement window, and preprocessing.
3. Obtain instrument calibration data, repeatability, resolution, drift, and environmental sensitivity.
4. Define the smallest physically meaningful effect with an external or pilot-based justification independent of the confirmatory dataset.
5. Estimate variance from a separate calibration/pilot dataset; calculate sample size for the selected test, alpha, power, and multiplicity policy.
6. Specify baseline construction, sham/control conditions, stopping rules, exclusion rules, and handling of missing or corrupted runs.
7. Freeze the analysis and acceptance rules before confirmatory data collection.

## Current decision

No numeric thresholds are derived here. This file is a limitation record, not a result. The physical protocol remains `ESPECIFICADO`. The synthetic indicator pilot remains a separate computational artifact and cannot be used as a substitute calibration dataset for the physical experiment.

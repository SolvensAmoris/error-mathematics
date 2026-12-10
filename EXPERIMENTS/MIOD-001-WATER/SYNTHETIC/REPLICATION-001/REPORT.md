# REPLICATION-001 report

**Status:** `REPLICADO`  
**Verdict:** `REPRODUCIDO`  
**GitHub Actions run:** [48629752596](https://github.com/SolvensAmoris/error-mathematics/actions/runs/48629752596)  
**Run commit:** `8e49683575dcbf555e46865afff1d92ace8b421d`  
**Reference commit:** `58c1ebbcbf666e4b83dd025f450c2304b53a04c0`  
**Declared seed:** `20261125`  
**Date:** 2026-12-10

## Scope

This is an independent containerized rerun of the synthetic indicator evaluation only. It does not execute the physical water/vibration protocol and cannot establish physical reorganization, causal identity, historical continuity, or phenomenal continuity.

## Environment

- Base image: Python 3.11.11 slim, pinned by digest `sha256:081075da77b2b55c23c088251026fb69a7b2bf92471e491ff5fd75c192fd38e5`.
- pip: 24.0.
- NumPy: 1.26.4.
- SciPy: not used by the source.
- Parameters: n=250; 200 evaluation replicates; 200 calibration replicates; seed 20261125.
- The original pilot did not record its runtime. This rerun environment is pinned, but cannot be assumed identical to the historical runtime.

## Execution evidence

- Source manifest: verified by the runner before execution.
- Original unit tests: **7/7 passed**.
- Field-by-field comparison: **42/42 passed**.
- Verdict: **REPRODUCIDO** under the declared tolerances.
- Rate tolerance: ±0.5 percentage points.
- Count tolerance: exact equality.
- Threshold tolerance: absolute difference ≤ 1e-12.

## C6 result

Across 200 evaluation replicates, the rerun reproduced the reference detection rates:
- Pearson: 4% (8/200 detections; 192/200 misses).
- dCor: 31% (62/200 detections; 138/200 misses).

The dCor result is not zero. It shows that the scalar change in dCor failed to distinguish the two designed nonlinear mechanisms in 69% of these runs under the specified calibration rule.

## Global synthetic confusion metrics

| Indicator | TP | FN | FP | TN | FPR | FNR |
|---|---:|---:|---:|---:|---:|---:|
| Pearson | 408 | 192 | 8 | 192 | 4% | 32% |
| dCor | 462 | 138 | 8 | 192 | 4% | 23% |

FDR depends on the synthetic scenario prevalence and is not a field estimate.

## Output provenance

The complete run outputs (`summary.json`, `replicate_results.csv`, and `diff_report.md`) were preserved as GitHub Actions artifact `miod-001-replication-results`, artifact ID `16446363858`, SHA-256 digest `11317d670241f90f71e6a3670d13e3c71cde2363de4cb57c0c7f5ce55e14c440`. The artifact is retained until 2027-01-09. See the linked workflow run.

## Interpretation boundary

The synthetic replication is complete and reproducible within this environment and declared comparison. It does not validate the physical MIOD-001 protocol, does not convert synthetic indicators into causal evidence about water, and does not discriminate H1/H2. The physical protocol remains `ESPECIFICADO`.

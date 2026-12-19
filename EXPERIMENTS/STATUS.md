# Experiment status registry

**Registry version:** 0.2  
**Baseline commit:** `58c1ebbcbf666e4b83dd025f450c2304b53a04c0`  
**Rule:** each experiment has exactly one current status from the controlled vocabulary below. Status describes the artifact's evidentiary state, not its scientific merit.

## Controlled vocabulary

| Status | Meaning |
|---|---|
| `ESPECIFICADO` | Protocol or design exists; execution is not established. |
| `REPORTADO` | Results are documented by an author or artifact, but reproducibility is not established. |
| `REPRODUCIBLE` | The same declared artifact has been rerun in a specified environment and reproduced within declared tolerances. This does not establish independent replication. |
| `REPLICADO` | An independent replication study reproduced a pre-existing result through an independently conducted execution and analysis by a separate analyst/team. Re-running the same code under the same author-controlled pipeline is insufficient by itself. |
| `EJECUTADO` | The specified experiment was run and its data/provenance are recorded. This does not imply success or replication. |
| `FALLIDO` | Execution or a predeclared criterion failed; preserve the failure record. |
| `RETIRADO` | The experiment was explicitly withdrawn; retain its history and rationale. |

A synthetic computation is not a physical execution. A reported result is not a reproducible result. A reproducible artifact is not automatically an independent replication. A status transition requires a dated record and evidence reference.

## Registry

| ACFI-001 v0.4 paired rest-position ablation | Synthetic paired schedule comparison / rest-position effect | `ESPECIFICADO` | `EXPERIMENTS/ACFI-001-PHASE-TRANSITIONS/PREREGISTRATION-v0.4.md`; SHA-256 `59d72d7f141e4607a322d0c94e229b98aa39ad73d1f2fa0d99ca3962d75476b7`; branch `research/acfi-001-v0.4-paired-rest-ablation` | Preregistered synthetic computation only; execution not yet verified. Model parameters remain illustrative and uncalibrated. |
| Experiment / artifact | Domain | Current status | Evidence / provenance | Limitation |
|---|---|---|---|---|
| ACFI-001 v0.3 pause ablation and stepped schedule controls | Synthetic schedule optimization / latent-term ablation | `EJECUTADO` | `EXPERIMENTS/ACFI-001-PHASE-TRANSITIONS/SYNTHETIC/PILOT-003/RESULTS.json` and `REPORT.md`; [CI run 50440466289](https://github.com/SolvensAmoris/error-mathematics/actions/runs/50440466289); source revision `fd0967f00f97c264d82c0d662d2607ae61b1bf1c`; preregistration SHA-256 `adbb8d0a165d9b465305b21ff167ad2b0d9917557bff3e7ac5c68047648a78b9`; raw artifact SHA-256 `f656a061ff0b8ec37e28e24cfe5b3f0daa2d9276aee5c07600c786c1ebb1f01a` | Synthetic execution only. The pause-family advantage is not universal across the L1 sensitivity grid; parameters remain illustrative and uncalibrated. No physical/material validation. |
| ACFI-001 v0.2 preregistered finite schedule search | Synthetic schedule optimization / sensitivity / convergence | `EJECUTADO` | `EXPERIMENTS/ACFI-001-PHASE-TRANSITIONS/SYNTHETIC/PILOT-002/RESULTS.json`; [CI run 50438926660](https://github.com/SolvensAmoris/error-mathematics/actions/runs/50438926660); source revision `c9a3009446bc3491e71ea157ae70ed21e5e487e7`; preregistration SHA-256 `52545cf625639cb21d17738b8e34fa1712464419a2383e925114bb990b0954ba` | Synthetic execution only. Result is conditional on the uncalibrated v0.1 surrogate and the frozen finite schedule spaces; no physical/material validation. |
| ACFI-001-PHASE-TRANSITIONS v0.1 / synthetic pilot 001 | Synthetic thermal/state-transition model | `EJECUTADO` | `EXPERIMENTS/ACFI-001-PHASE-TRANSITIONS/SYNTHETIC/PILOT-001/RESULTS.json`; [CI run 50437787893](https://github.com/SolvensAmoris/error-mathematics/actions/runs/50437787893); repository revision `d3b6f19a91eadd115ca6cffa0ddd976fca18cb7c` | Executed synthetic surrogate only. Pilot schedules exploratory and not preregistered; no material calibration, physical execution, hardware, or device-performance claim. Does not confirm H1. |
| MIOD-001-WATER protocol v0.1 / v0.2-draft | Physical water/vibration | `ESPECIFICADO` | `protocol.md`, `protocol-v0.2.md`, `operationalization.md`, `acceptance_criteria.json`, `variables.csv`; baseline `58c1ebbcbf666e4b83dd025f450c2304b53a04c0` | v0.2 is non-executable; sensors, units, thresholds, calibration, power, stopping, and exclusion rules remain pending. No physical data collected. |
| MIOD-001 synthetic pilot | Synthetic indicator simulation | `REPORTADO` | `EXPERIMENTS/MIOD-001-WATER/SYNTHETIC/pilot_summary.json`; source `miod_synthetic.py` | Reported synthetic results; the original pilot runtime and raw replicate output were not preserved in the baseline repository. |
| MIOD-001 synthetic rerun 001 | Synthetic indicator simulation | `REPRODUCIBLE` | [Coverage-aware CI run 48825557587](https://github.com/SolvensAmoris/error-mathematics/actions/runs/48825557587); `REPLICATION-001/REPORT.md`; 51/51 checks passed; 44/45 reference leaves mapped, one explicit narrative exclusion, zero unclassified | Same source code and declared seed in a pinned container. The original pilot runtime was not recorded. This is not independent replication and does not validate physical MIOD-001 or H1/H2. |

## Export records

- **2026-12-17** — The run-48825557587 artifact (`miod-001-replication-results`, ID 16544746899) was durably exported to `SYNTHETIC/REPLICATION-001/ARCHIVE-001/` with `SHA256SUMS.txt` (issue #7, part A). No status transition. Zenodo deposit with DOI remains pending.

## Change control

- Do not overwrite historical summaries or source artifacts to make them match a rerun.
- Record each status change in the same pull request that supplies its evidence.
- Use one status per registered experiment. If a workflow has distinct physical and synthetic components, register them separately.
- `REPRODUCIBLE` describes artifact-level reproducibility under a declared environment and comparison.
- `REPLICADO` requires an independent replication study, not merely a second execution of the same code by the same author.

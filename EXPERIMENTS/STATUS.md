# Experiment status registry

**Registry version:** 0.1  
**Baseline commit:** `58c1ebbcbf666e4b83dd025f450c2304b53a04c0`  
**Rule:** each experiment has exactly one current status from the controlled vocabulary below. Status describes the artifact's evidentiary state, not its scientific merit.

## Controlled vocabulary

| Status | Meaning |
|---|---|
| `ESPECIFICADO` | Protocol or design exists; execution is not established. |
| `REPORTADO` | Results are documented by an author or artifact, but independent reproduction is not established. |
| `REPLICADO` | An independent run reproduced the declared result within predeclared tolerances. |
| `EJECUTADO` | The specified experiment was run and its data/provenance are recorded. This does not imply success or replication. |
| `FALLIDO` | Execution or a predeclared criterion failed; preserve the failure record. |
| `RETIRADO` | The experiment was explicitly withdrawn; retain its history and rationale. |

A synthetic computation is not a physical execution. A reported result is not a replicated result. A status transition requires a dated record and evidence reference.

## Registry

| Experiment / artifact | Domain | Current status | Evidence / provenance | Limitation |
|---|---|---|---|---|
| MIOD-001-WATER protocol v0.1 / v0.2-draft | Physical water/vibration | `ESPECIFICADO` | `protocol.md`, `protocol-v0.2.md`, `operationalization.md`, `acceptance_criteria.json`, `variables.csv`; baseline `58c1ebbcbf666e4b83dd025f450c2304b53a04c0` | v0.2 is non-executable; sensors, units, thresholds, calibration, power, stopping, and exclusion rules remain pending. No physical data collected. |
| MIOD-001 synthetic pilot | Synthetic indicator simulation | `REPORTADO` | `EXPERIMENTS/MIOD-001-WATER/SYNTHETIC/pilot_summary.json`; source `miod_synthetic.py` | Reported synthetic results; independent rerun not yet recorded. |
| MIOD-001 synthetic replication 001 | Synthetic indicator simulation | `REPLICADO` | [Run 48629752596](https://github.com/SolvensAmoris/error-mathematics/actions/runs/48629752596); `REPLICATION-001/REPORT.md`; 42/42 checks passed | Reproduces the reported synthetic pilot within declared tolerances. Does not validate physical MIOD-001 or H1/H2. |

## Change control

- Do not overwrite historical summaries or source artifacts to make them match a rerun.
- Record each status change in the same pull request that supplies its evidence.
- Use one status per registered experiment. If a workflow has distinct physical and synthetic components, register them separately.
- `REPLICADO` is reserved for an independently executed comparison against a pre-existing reference with declared tolerances.

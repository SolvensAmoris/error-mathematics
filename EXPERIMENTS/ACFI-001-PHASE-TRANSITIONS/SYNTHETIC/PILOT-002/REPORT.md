# ACFI-001 v0.2 — Preregistered synthetic search 001

**Classification:** preregistered synthetic computation  
**Execution:** completed successfully in GitHub Actions  
**Physical execution:** none

## Provenance

- Workflow run: [50438926660](https://github.com/SolvensAmoris/error-mathematics/actions/runs/50438926660)
- Job: `155630227099`
- Source revision: `c9a3009446bc3491e71ea157ae70ed21e5e487e7`
- Runtime: Python 3.12.16
- Unit tests: 10/10 passed
- Preregistration SHA-256: `52545cf625639cb21d17738b8e34fa1712464419a2383e925114bb990b0954ba`
- Raw CI artifact: [acfi-001-v0.2-results.zip](https://github.com/SolvensAmoris/error-mathematics/actions/runs/50438926660/artifacts/17288664371)
- Raw artifact ZIP SHA-256: `073da55c5a07d4f45df8c11e4f3a5b952331ed84e947c1494beba661e33e6690`

The workflow verified the preregistration digest before running the tests and search.

## Frozen comparison

Both arms used the same initial state, 40 model-energy units, 2.4 model-time units, 12 slots, and maximum power 20.

- Single-pulse search: 6 admissible schedules.
- Phased search: 613 admissible schedules.
- Objective: maximize terminal order; among ties, minimize peak-temperature proxy.
- Pareto outcomes: maximize terminal order and minimize peak-temperature proxy.

| Metric | Best single pulse | Best phased schedule |
|---|---:|---:|
| Terminal order proxy | 0.729976 | 0.729976 |
| Peak temperature proxy | 3.867995 | 3.805454 |
| Final temperature proxy | 3.801512 | 3.805454 |
| Input energy | 40.000000 | 40.000000 |
| Signed exported heat | 2.714860 | 2.675435 |
| Elapsed time | 2.400000 | 2.400000 |
| Energy residual | 2.13e-14 | 7.11e-15 |

The selected phased schedule is `20,20,20,20,20,20,20,20,20,10,0,10`; the selected single pulse is ten consecutive slots at power 20 followed by two zero-power slots.

## Base result

Within the frozen surrogate and finite schedule spaces, the selected phased schedule has the same terminal order and a lower peak-temperature proxy by 0.062541 model units. Under the preregistered two-objective rule, it Pareto-dominates the selected single-pulse optimum.

This is not an increase in terminal order. It is a lower modeled peak at equal modeled order, energy, and horizon. The small difference is a property of this model, not evidence about a real material.

## Sensitivity

The 81-scenario full factorial grid independently varied crystallization rate, melt rate, crystallization-window lower bound, and melt threshold by factors 0.5, 1.0, and 1.5.

- Phased Pareto dominance: 73/81 scenarios (90.1%).
- Trade-off: 8/81 scenarios (9.9%).
- Single-pulse dominance: 0.
- Exact ties: 0.

In all eight trade-off scenarios, the phased schedule had a higher order proxy but also a higher peak-temperature proxy. The direction of the base result is therefore not universal across the declared parameter grid.

## Numerical convergence

The complete search was repeated at `dt = 0.01`, `0.005`, and `0.0025`.

- Selected schedule IDs remained unchanged in both arms.
- Maximum change between the two finest resolutions across terminal order and peak temperature: 0.0003544.
- Preregistered tolerance: 0.001.
- Convergence criterion: **passed**.

## Epistemic classification

- Preregistration digest checked before execution: **VERIFIED**.
- Software tests: **10/10 PASSED**.
- Frozen finite schedule search: **EXECUTED**.
- Base model-level Pareto comparison: **SUPPORTED WITHIN THIS SURROGATE**.
- Sensitivity: **73 dominance / 8 trade-off**.
- Real PCM behavior, heat recovery, device energy savings, resistance reduction, or electron-scattering claims: **NOT DEMONSTRATED**.

## Interpretation

The original critique was correct: equal energy alone was insufficient, and the exploratory v0.1 schedules could not support confirmation. Version 0.2 repairs those specific defects by fixing equal energy and time, exhaustively enumerating declared finite schedule spaces, preregistering the objective and sensitivity grid, and checking numerical convergence.

It does not repair the central limitation of the toy model: the equations and parameters remain phenomenological and uncalibrated. A positive result here only says that, under these equations and this finite search, an interrupted schedule can attain the same terminal order with a lower modeled peak temperature.

The next valid step is independent mathematical review of the model equations and schedule-space definition, followed by a literature-calibrated material model as a separate version. Do not call this physical confirmation.

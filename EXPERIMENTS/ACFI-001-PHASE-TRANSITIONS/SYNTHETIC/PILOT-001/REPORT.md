# ACFI-001 — Synthetic pilot 001 report

**Classification:** exploratory synthetic run  
**Execution:** completed in GitHub Actions  
**Physical execution:** no  
**Confirmatory status:** not confirmatory; schedules were selected during exploration.

## Execution provenance

- Workflow run: [50437787893](https://github.com/SolvensAmoris/error-mathematics/actions/runs/50437787893)
- Job: `155626518634`
- Repository revision: `d3b6f19a91eadd115ca6cffa0ddd976fca18cb7c`
- Simulator source revision: `53b32b3ca6be032b9d68b599581e9dcc8fa8530a`
- Runtime: Python 3.12
- Command: `python EXPERIMENTS/ACFI-001-PHASE-TRANSITIONS/src/acfi001_sim.py`
- Raw structured summary: [RESULTS.json](RESULTS.json)

## Comparison

Both schedules use the same initial state, model parameters, and nominal input energy (40 dimensionless energy units, within floating-point tolerance).

| Metric | Single pulse | Phased schedule |
|---|---:|---:|
| Input energy | 40.0000 | 40.0000 |
| Elapsed time | 2.0000 | 2.4000 |
| Final order proxy | 0.6261 | 0.7292 |
| Peak temperature proxy | 3.8688 | 3.8485 |
| Signed exported heat | 1.9383 | 2.2440 |
| Energy-balance residual | -7.82e-14 | -8.53e-14 |

The phased schedule consists of heat (0.8 time units), relax (0.4), and anneal (1.2). The model's order proxy increases during the zero-power relaxation interval because the temperature remains inside the model's declared crystallization window.

## Result

Within this synthetic surrogate, equal nominal input energy produced:
- a higher terminal order parameter in the phased arm;
- a slightly lower peak-temperature proxy;
- a longer elapsed time;
- a larger amount of signed heat export.

This is a trade-off, not a demonstrated energy saving. The model does not establish that a real PCM material behaves this way.

The energy residuals are near floating-point roundoff because the update equation is constructed to satisfy the discrete accounting identity. This is a software/model consistency check, not independent evidence that the surrogate accurately represents thermodynamics.

## Epistemic classification

- Synthetic code execution: **VERIFICADO**.
- Five unit tests at the earlier revision and six at the pilot execution revision: **VERIFICADO IN CI**.
- Discrete energy bookkeeping within the surrogate: **VERIFICADO NUMÉRICAMENTE**.
- Advantage in a real PCM device: **NO DEMOSTRADO**.
- Reduced electron scattering, friction, or electrical resistance: **NO INVESTIGADO / NO DEMOSTRADO**.
- Confirmatory support for H1: **NO**. The pilot schedules were exploratory and were not preregistered.

## Next experimental requirement

Before a confirmatory run, freeze a finite schedule set, parameter values, initial conditions, terminal criterion, numerical tolerance, and comparison rule in protocol v0.2. Add a step-size convergence check and test sensitivity to the phenomenological parameter set. Only after the surrogate passes those checks should material-specific parameters be considered.

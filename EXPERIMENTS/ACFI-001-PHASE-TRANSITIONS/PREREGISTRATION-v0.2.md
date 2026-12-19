# ACFI-001 v0.2 — Preregistration

**Freeze date:** 2026-12-18 (America/Tijuana)  
**Classification:** confirmatory synthetic computation within a declared phenomenological model  
**Status before execution:** preregistered; no v0.2 output inspected  
**Physical execution:** none

## 1. Question

Within the fixed v0.1 dimensionless phenomenological simulator, does the best schedule in a finite, preregistered phased schedule set Pareto-dominate the best single-pulse schedule when both receive identical total input energy and share an identical elapsed-time horizon?

This tests a property of this surrogate and its finite schedule spaces only. It does not test a real PCM material or a physical architecture.

## 2. Fixed model

Use the existing ACFI-001 v0.1 simulator without changing its transition equations.

Base parameters:
- ambient = 0
- heat_capacity = 10
- thermal_conductance = 0.5
- latent_coefficient = 1
- crystallization_low = 1.5
- melt_threshold = 5
- crystallization_rate = 0.8
- melt_rate = 1
- integration step dt = 0.01

Initial state: temperature = 0, order = 0.

## 3. Shared resource constraints

- Total horizon: T = 2.4 model-time units.
- Total input energy: E = 40 model-energy units.
- Maximum input power: P_max = 20.
- Slot duration: 0.2; exactly 12 slots.
- Every schedule must have total energy 40 within absolute tolerance 1e-10.
- Every schedule is evaluated over the complete 2.4-unit horizon, including zero-power slots.
- No schedule may exceed P_max.

## 4. Frozen schedule spaces

### Single-pulse arm

Enumerate exactly six rectangular, constant-power schedules:
- pulse occupies 10 slots, power 20, with start slot 0, 1, or 2;
- pulse occupies 11 slots, power 40/2.2, with start slot 0 or 1;
- pulse occupies 12 slots, power 40/2.4, with start slot 0.

All other slots have zero power. No other pulse shape, amplitude, or start time is admissible.

### Phased arm

Enumerate every 12-slot sequence with each slot power in {0, 10, 20}, total input energy exactly 40, and at least one zero-power slot that has positive-power slots both before and after it. This is the complete finite phased schedule set; no schedule may be added after outputs are inspected.

The schedule generator must produce exactly 613 unique phased schedules and six unique single-pulse schedules. A count mismatch invalidates the run.

## 5. Objectives and comparison

For each arm, evaluate every admissible schedule. The primary outcome is terminal order x_f, maximized. Among schedules tied on x_f within absolute tolerance 1e-12, select the schedule with the lowest peak-temperature proxy. Resolve any remaining tie by lexicographic schedule identifier.

Also report the full Pareto front for the two outcomes:
- maximize terminal order x_f;
- minimize peak-temperature proxy T_peak.

A phased result Pareto-dominates the selected single-pulse optimum only if x_f(phased) >= x_f(single) - 1e-12 and T_peak(phased) <= T_peak(single) + 1e-12, with at least one strict inequality beyond tolerance. If neither arm dominates, report a trade-off. Do not collapse the two outcomes into an unreported scalar score.

All runs must also report energy, exported heat, final temperature, elapsed time, and energy-balance residual. Equal energy and equal horizon are constraints, not inferred from rounded display values.

## 6. Sensitivity grid

Run a full factorial grid of 81 parameter scenarios. Independently multiply each of the following base parameters by each factor in {0.5, 1.0, 1.5}:
- crystallization_rate;
- melt_rate;
- crystallization_low;
- melt_threshold.

All other parameters and the schedule spaces remain fixed. Use dt = 0.01 for this grid. Report every scenario and classify whether the phased selected schedule dominates, ties, or trades off against the selected single-pulse schedule under the two declared outcomes.

## 7. Numerical convergence

At the base parameter set, repeat the complete schedule search using dt = 0.01, 0.005, and 0.0025. The slot duration (0.2) is divisible by all three steps. Report selected schedule identifiers and all primary outcomes at each resolution.

Convergence criterion: selected schedule identifiers must remain unchanged, and the absolute change in each arm's x_f and T_peak between the two finest resolutions must be <= 1e-3. If not, mark convergence failed; do not adjust the criterion after execution.

## 8. Falsification and interpretation

The model-level claim of phased Pareto dominance is falsified for this preregistered search if the phased selected result does not Pareto-dominate the selected single-pulse result at the base parameter set.

Sensitivity is descriptive robustness, not a replacement for the base test. Report the fraction of the 81 scenarios in which phased schedules dominate, tie, or trade off.

This experiment cannot establish material kinetics, physical heat transfer, electrical resistance, electron scattering, energy savings in a device, or hardware feasibility. All parameters are dimensionless illustrative values and are not calibrated to GST or another material.

## 9. Provenance and change control

Before execution, commit this file and its SHA-256 digest. Preserve the exact source revision, runtime, raw output, and test results. Any change to equations, parameters, schedule spaces, objectives, tolerances, or sensitivity grid requires a new protocol version and a new preregistration. Never overwrite v0.1 pilot outputs.

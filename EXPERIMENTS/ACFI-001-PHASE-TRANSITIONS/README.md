# ACFI-001 — Phase-transition computation laboratory

**Status:** `ESPECIFICADO`  
**Version:** 0.1  
**Branch:** `research/acfi-001-phase-transition-lab`  
**Domain:** computational / synthetic model; no physical execution.

## Purpose

Test whether an explicitly phased control schedule can be represented and audited as a sequence of state transitions with declared preconditions, postconditions, invariants, and an energy ledger. The initial reference case is a phenomenological phase-change-memory (PCM) surrogate.

This experiment does **not** claim a new device architecture, a measured PCM improvement, or a validated material model. No samples, chips, laboratory measurements, or hardware are used.

## Research question

Under a fixed, declared synthetic model, can a multi-phase pulse schedule reach a target material-state proxy while satisfying the same terminal constraints as a single-pulse reference, and how do energy input, heat export, elapsed time, and energy-balance residual compare?

A lower energy value is not presumed. The experiment is designed to permit neutral or negative outcomes.

## Repository interfaces

- Mathematical vocabulary and invariant discipline: `INVARIANCE.md`.
- Research and evidence rules: `PRINCIPLES.md`.
- Existing phase-DAG reference: [emantergia](https://github.com/SolvensAmoris/emantergia). It is consulted as an architectural reference, not imported as a physical law.
- ACFI analogies from historical alchemy are hypothesis generators only. They are not premises or evidence.

## Contents

- `PROTOCOL.md`: question, hypotheses, comparison, controls, and stopping rules.
- `MODEL.md`: state space, transitions, ledger, and limits of the surrogate.
- `hypotheses.json`: machine-readable hypotheses and falsifiers.
- `src/acfi001_sim.py`: deterministic synthetic thermal/state-transition model.
- `tests/test_acfi001_sim.py`: invariant and accounting checks.
- `SYNTHETIC/PILOT-001/`: exploratory CI execution record and structured results.

## Status discipline

The synthetic pilot has been executed and recorded. The experiment registry status is `EJECUTADO` for the synthetic component only; no physical execution is claimed. A passing synthetic test can establish only properties of this code and model. It cannot establish physical PCM performance. The experiment must not be marked `EJECUTADO` as a physical experiment.

## Core rule

**Analogy generates; formalization specifies; proof establishes mathematical claims; simulation checks declared models; physical measurement is required for claims about real devices.**

## v0.2 — preregistered finite schedule search

The v0.1 exploratory pilot remains immutable. Version 0.2 uses the v0.1 surrogate equations but freezes the comparison before execution in `PREREGISTRATION-v0.2.md`.

- Shared budget: 40 dimensionless energy units.
- Shared horizon: 2.4 time units.
- Maximum input power: 20.
- Fixed grid: 12 slots of 0.2.
- Single-pulse search: exactly 6 admissible schedules.
- Phased search: exactly 613 admissible schedules.
- Primary comparison: maximize terminal order; among ties minimize peak-temperature proxy.
- Also report the two-objective Pareto front, without hiding trade-offs in a scalar score.
- Sensitivity: full factorial 3^4 = 81 scenarios; four kinetic/window parameters varied independently by factors 0.5, 1.0, and 1.5.
- Convergence: complete search at dt = 0.01, 0.005, and 0.0025.

The preregistration SHA-256 is pinned in `PREREGISTRATION-v0.2.sha256`. CI must verify this digest before running the search. Results are synthetic and conditional on the toy model; no material calibration or physical execution is claimed.


## v0.3 — pause ablation and matched stepped controls

Version 0.3 preserves the v0.2 artifacts and introduces a new preregistered comparison. The decisive contrast is not rectangular pulse versus phased schedules, but stepped schedules with an internal zero-power interval versus stepped schedules with no internal zero-power interval.

- Both stepped families use the same 12-slot horizon, energy budget, maximum power, and slot alphabet {0, 10, 20}.
- The schedule generator partitions all 1,221 admissible stepped vectors into 608 no-pause schedules and 613 with-pause schedules.
- The six rectangular single-pulse schedules remain a secondary historical reference.
- Latent-term ablation: L=0 and L=1. The latter is the illustrative v0.2 baseline, not a calibrated material value.
- Sensitivity: 81 parameter scenarios at each latent condition, with all three families re-optimized in every scenario.
- Convergence: dt = 0.01, 0.005, and 0.0025 for all families and both latent conditions.

The exact protocol and digest are pinned in `PREREGISTRATION-v0.3.md` and `PREREGISTRATION-v0.3.sha256`. CI verifies the digest before executing the search. Results remain synthetic and conditional on the uncalibrated v0.1 surrogate.

## v0.4 — paired rest-position ablation

Version 0.4 pairs every one of the 613 internal-rest schedules from v0.3 with two controls: all rest slots moved to the tail (T) and all rest slots moved to the head (L). The order and values of active power slots are preserved. No pair is deduplicated.

- 613 I/T pairs and 613 I/L pairs.
- Each pair preserves energy, horizon, power multiset, rest-slot count, and active-slot relative order.
- Pair-level material improvement requires a peak reduction of at least 1e-3 without a terminal-order loss beyond 1e-12.
- Support thresholds: 75% for each paired contrast; falsification threshold: below 50%.
- Sensitivity: 81 full re-optimized scenarios independently at L0 and L1.
- Convergence: dt = 0.01, 0.005, and 0.0025.
- Optional per-step ledger instrumentation reports signed heat export during rest/active slots and order change during rest without changing model equations.

The preregistration and digest are pinned in `PREREGISTRATION-v0.4.md` and `PREREGISTRATION-v0.4.sha256`. CI verifies the digest before tests and execution. This tests rest position within the synthetic surrogate only; it does not compare rest against no rest or establish a physical mechanism.

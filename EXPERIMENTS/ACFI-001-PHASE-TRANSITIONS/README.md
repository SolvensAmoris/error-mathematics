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

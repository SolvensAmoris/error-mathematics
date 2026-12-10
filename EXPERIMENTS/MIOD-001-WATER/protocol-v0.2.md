# MIOD-001 — Operational protocol draft

**Version:** 0.2-draft  
**Date:** 2026-12-10  
**Status:** `ESPECIFICADO`, NOT EXECUTABLE  
**Supersedes:** nothing. Version 0.1 remains immutable.

## 1. Purpose

This draft separates the physical protocol's intended structure from the unresolved parameters required for execution. It does not authorize data collection or claim that the experiment has been operationalized.

## 2. Primary outcomes

No primary outcome is selected yet. Candidate observables in v0.1 include surface displacement over time, dominant oscillation frequencies, spatial coherence, and recovery after perturbation. At most two may be promoted to primary outcomes after instrument feasibility and measurement validity are established.

For each selected outcome, the final protocol must specify:
- sensor and model or instrument identifier;
- physical quantity and unit;
- acquisition rate and analysis window;
- location and geometry;
- calibration procedure and uncertainty;
- preprocessing and quality-control rules.

## 3. Conditions

The design retains the v0.1 condition structure: baseline, sham, controlled vibration, and post-perturbation recovery. Exact treatment levels, order randomization, repetitions, and exposure durations remain pending.

## 4. Acceptance criteria

No numerical acceptance threshold is currently justified. Return-to-baseline criteria must be derived from instrument resolution, baseline variability, drift, and a prespecified minimum effect of interest. They must state the equivalence margin, number and duration of windows, and uncertainty method. Failure to reject a difference is not evidence of equivalence.

Machine-readable placeholders are maintained in `acceptance_criteria.json`. Null values mean not specified, not zero and not permission to choose values after observing confirmatory data.

## 5. Calibration and power

Baseline construction, calibration frequency, maximum tolerable drift, minimum effect of interest, alpha, target power, variance estimate, and sample size are all pending. No power claim is made.

## 6. Stopping, exclusion, and missing data

The final protocol must define safety stopping conditions, instrument-failure criteria, exclusion reasons, retained failed trials, and missing-data handling before confirmatory collection. Until then, execution is not authorized by this draft.

## 7. Provenance

Each run must record the protocol version and hash, date/time, operator, instrument identifiers, calibration record, treatment assignment, raw-data hashes, analysis version, deviations, and exclusion decisions.

## 8. Decision

This draft does not promote MIOD-001 to `EJECUTADO`. It remains `ESPECIFICADO` until a complete, reviewed, preregisterable protocol exists and physical runs are recorded.

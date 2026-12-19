# ACFI-001 v0.5 — Computational Execution Plan

**Status:** `DRAFT_NOT_FROZEN`  
**Purpose:** define a low-cost, reproducible benchmark before authorizing the v0.5 campaign.  
**Scope:** synthetic computation only. No physical execution or material claims.

## 1. Frozen design inputs (not yet frozen as a protocol)

The v0.5 design under review uses:
- 232,370 source schedules, each with 16 slots of 0.15 time units;
- total horizon 2.4 and total input energy 36;
- power levels {0, 10, 20}, with at least one internal zero;
- two latent conditions, L0 and L1;
- 81 sensitivity scenarios in the main sweep;
- paired arms I and T.

The intended time grid remains:
- main sweep: dt = 0.005, 480 steps per simulation;
- base convergence: dt = 0.0025, 960 steps per simulation;
- base convergence: dt = 0.00125, 1,920 steps per simulation.

Expected full-campaign accounting, subject to independent count tests:
- main sweep: 75,287,880 simulations; 36,138,182,400 steps;
- convergence at 0.0025: 929,480 simulations; 892,300,800 steps;
- convergence at 0.00125: 929,480 simulations; 1,784,601,600 steps;
- total: 77,146,840 simulations; 38,815,084,800 steps.

These are operation-count projections, not measured runtime.

## 2. Sampling unit and nine pilot groups

The sampling unit is one source schedule ID, not one individual model invocation. The same sampled IDs are carried through all three execution phases so that phase timings are paired.

Create nine mutually exclusive, exhaustive groups from two dimensions:

| Phase | Resolution/workload | Structural tier |
|---|---|---|
| 1 | Main sweep, dt = 0.005 | Easy / Typical / Costly |
| 2 | Base convergence, dt = 0.0025 | Easy / Typical / Costly |
| 3 | Base convergence, dt = 0.00125 | Easy / Typical / Costly |

Define the structural tiers before any timing:
- **Easy:** exactly 1 internal zero slot.
- **Typical:** exactly 2 internal zero slots.
- **Costly:** 3 or 4 internal zero slots.

An internal zero is a zero-power slot with at least one positive-power slot before it and at least one positive-power slot after it. Count internal zero slots, not all zero slots. These definitions depend only on the source schedule, never on measured duration, thermal output, or EARLY/LATE classification.

**Important limitation:** all schedules have the same slot count and horizon, and the simulator advances a fixed number of time steps at each dt. The three tiers are therefore structural coverage strata, not a claim that the simulator necessarily performs more operations for schedules with more internal rests. The pilot tests whether observed wall time differs; it must not assume that it does.

The enumerator must independently establish:
- exactly 232,370 valid source schedules;
- every source schedule belongs to exactly one structural tier;
- exact population counts N_g for the three tiers, with sum N_g = 232,370;
- no overlap and no omitted schedule IDs.

If any tier has fewer than 30 schedules, measure its full population.

## 3. Sample selection

- Select up to 30 source schedule IDs uniformly at random without replacement from each structural tier.
- Use and record the fixed seed: `20261218`.
- The same selected IDs are reused in all three phases.
- Maximum sample: 90 unique source schedules, represented in each of the three phases (270 schedule-phase observations).
- Record the complete selected ID list, each tier's N_g and n_g, seed, sampler/version, and a SHA-256 digest of the sample manifest before timing begins.

This is not “270 individual simulations.” Each sampled schedule expands into the preregistered workload for its phase.

## 4. Pilot workload expansion

For each sampled source schedule:

**Phase 1 — main sweep**
- 81 sensitivity scenarios × 2 latent conditions × 2 paired arms (I/T);
- 324 model invocations per source schedule;
- dt = 0.005, 480 steps per invocation.

**Phase 2 — base convergence**
- 2 latent conditions × 2 paired arms (I/T);
- 4 model invocations per source schedule;
- dt = 0.0025, 960 steps per invocation.

**Phase 3 — fine convergence**
- same 4 paired invocations per source schedule;
- dt = 0.00125, 1,920 steps per invocation.

At the maximum sample of 90 schedules, the pilot therefore contains:
- 29,160 phase-1 invocations;
- 360 phase-2 invocations;
- 360 phase-3 invocations;
- **29,880 model invocations total**;
- **15,033,600 integration steps total**.

These counts must be generated from the manifest and checked by code, not manually trusted. If the v0.5 implementation changes the expansion rules, update this plan before running the pilot.

## 5. What to measure

Use the same runner class, Python version, dependency lock, numerical flags, and execution path intended for the campaign.

For every lot and sampled source schedule, record:
- monotonic wall duration, start/end timestamps, and phase;
- source schedule ID, structural tier, resolution, scenario ID, L0/L1, and I/T arm;
- requested and completed integration steps;
- success/failure and exception category;
- retry number and retry reason;
- process/runner metadata (OS image, CPU model/architecture, logical cores, Python version);
- time spent in setup, simulation, aggregation, serialization, and artifact upload, separately where measurable.

The lot wall duration used for budget accounting includes runner startup after job start, setup, simulation, aggregation, serialization, upload, and any retry execution. Queue wait before a runner starts is reported separately and excluded from accumulated execution wall time. Human review time is excluded.

## 6. Estimation and uncertainty

For each phase p and structural tier g, calculate:
- population size N_g;
- sample size n_g;
- mean per-source-schedule wall cost t̄_pg;
- standard deviation, median, 90th percentile, minimum, and maximum;
- a 95% confidence interval for the stratum mean.

Estimate the campaign's compute wall cost by phase:
`T_hat_p = sum_g N_g * t̄_pg`

Then:
`T_hat_total = sum_p T_hat_p`

Do not use the unweighted average of the nine group means. Use actual N_g weights and preserve phase-specific costs.

Report uncertainty using a stratified bootstrap over sampled source schedule IDs, preserving the phase pairing and applying the finite-population correction where appropriate. Use at least 10,000 bootstrap replicates and record the implementation/version and seed. Also report raw distributions; a 95% interval is an uncertainty summary, not a guarantee. With only 30 observations per group, a wide interval is an acceptable result.

Because the simulator has a fixed integration-step count per schedule at a given dt, also report normalized time per integration step. If structural tiers show no material timing difference, retain the stratified results but state that the pilot found no evidence of tier-dependent runtime.

## 7. Sequential expansion and stop rule

Initial sample: up to 30 schedules per tier.

After the initial pilot:
- If the upper 95% uncertainty bound for total projected execution time is below 72 hours, the computational budget gate may pass.
- If the interval overlaps 72 hours, expand only the tier(s) contributing most to uncertainty, in preregistered increments of 15 additional schedules per tier, up to a census of that tier.
- If the lower 95% uncertainty bound exceeds 72 hours, stop: the campaign is projected to exceed the assigned budget.
- If uncertainty remains decision-changing after census or the pilot budget is exhausted, mark **UNRESOLVED / STOP**. Do not proceed by choosing a favorable point estimate.

The pilot has its own cumulative execution ceiling of **5.5 hours**, included within (not added to) the 72-hour total cap. If the pilot reaches that ceiling before the decision is resolved, stop and report the result as unresolved. No sample reduction, universe truncation, or time-grid change is permitted. Pilot outputs may count as completed campaign work only if they were produced with the exact preregistered commit, parameters, resolution, and runtime configuration and are retained with full provenance. Otherwise, the full-campaign estimate must add the pilot cost rather than silently treating pilot runs as reusable.

## 8. Execution budget and retries

- Provisional total cap: **72 hours cumulative execution wall time**, defined as the sum of measured lot durations across all phases and retries, not elapsed calendar time.
- Maximum individual lot duration: **5.5 hours**.
- Maximum retries: one per lot, only for a documented infrastructure failure.
- Retry execution time counts toward both the lot and cumulative caps.
- A second failure, a scientific/software error, or an unexplained timeout is not grounds for another retry; mark the affected lot failed and stop/review.
- Stop before full campaign execution if the benchmark does not clear the 72-hour gate.

The 72-hour cap is an assigned compute budget, not a runtime prediction and not a promise that the campaign fits within one billing month.

## 9. Preservation and provenance

**GitHub repository:** `SolvensAmoris/error-mathematics`  
Preserve source code, preregistration, this plan, tests, sample manifest, run manifests, verification scripts, and concise reports in Git.

**Zenodo:** deposit each closed, versioned result package with a DOI. Include raw results, sample/run manifests, SHA-256 checksums, source commit, preregistration digest, software/runtime metadata, and a README describing reproduction. Verify the resulting DOI and downloaded package hashes.

Zenodo's ordinary per-record limits and any quota extension must be checked against the measured package size before deposit. Do not split records to evade limits. GitHub Actions artifacts are temporary transport only, not the permanent archive.

Before campaign execution, verify repository visibility, runner class, Actions billing/quota, and the expected archive size. The repository is currently public; standard GitHub-hosted runners for public repositories are free, but the actual runner and workflow configuration must still be recorded.

## 10. Required gates before freezing

1. Independently verify the 232,370 schedule count and the three structural-tier population counts.
2. Verify disjointness and exhaustiveness of the nine phase/tier groups.
3. Verify sample selection reproducibility from the fixed seed.
4. Verify pilot invocation and integration-step counts.
5. Verify timing instrumentation does not change simulator equations or output values.
6. Run the pilot and publish raw measurements plus uncertainty analysis.
7. Confirm the 72-hour decision rule and preservation destination.
8. Only then update status from `DRAFT_NOT_FROZEN`, close the budget, and calculate the plan digest.

No full v0.5 campaign is authorized by this document. Any change to the universe, malla, strata, sample rule, workload expansion, statistical method, or stop rule requires a documented plan revision before execution.

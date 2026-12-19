# ACFI-001 v0.3 — Preregistration: pause ablation and schedule-shape controls

**Freeze date:** 2026-12-18 (America/Tijuana)  
**Classification:** preregistered synthetic computation within the unchanged v0.1 phenomenological simulator  
**Status before execution:** preregistration and analysis code committed; no v0.3 outputs inspected  
**Physical execution:** none

## 1. Question and scope

Does requiring an internal zero-power interval improve the Pareto outcome (terminal order and peak-temperature proxy) relative to an otherwise identical exhaustive family of stepped-power schedules that has no internal zero-power interval?

The primary contrast is **stepped schedules with an internal pause versus stepped schedules without an internal pause**. The six rectangular single-pulse schedules are retained as a secondary historical reference, not as the decisive control.

This tests only the declared dimensionless surrogate and finite schedule spaces. It does not test PCM, GST, physical heat transfer, or a device.

## 2. Fixed simulator and latent-term ablation

Use the existing `acfi001_sim.py` transition equations without modification. All parameters remain at the v0.2 base values unless varied below:

- ambient = 0
- heat_capacity = 10
- thermal_conductance = 0.5
- crystallization_low = 1.5
- melt_threshold = 5
- crystallization_rate = 0.8
- melt_rate = 1
- integration step dt = 0.01
- initial temperature = 0; initial order = 0

Run two predeclared latent-coefficient conditions:
- **L0:** `latent_coefficient = 0.0` (latent-term ablation).
- **L1:** `latent_coefficient = 1.0` (the existing illustrative baseline, not a calibrated value).

No value of `latent_coefficient` in this protocol is described as calibrated. The L0/L1 contrast tests model dependence only.

## 3. Shared resource constraints

All schedule families use:
- exactly 12 slots of duration 0.2;
- full elapsed-time horizon T = 2.4, including zero-power slots;
- total input energy E = 40 within absolute tolerance 1e-10;
- maximum power P_max = 20;
- slot-power alphabet {0, 10, 20} for the two stepped families.

No schedule may be removed or added after outputs are inspected.

## 4. Frozen schedule families

### A. Rectangular single-pulse reference

Retain exactly the six v0.2 schedules:
- 10 slots at power 20, starts 0, 1, or 2;
- 11 slots at power 40/2.2, starts 0 or 1;
- 12 slots at power 40/2.4, start 0.

This arm is a secondary historical reference only.

### B. Stepped, no internal pause

Enumerate every 12-slot vector over {0, 10, 20} with total power-slot sum 200, subject to this rule: every slot from the first positive-power slot through the last positive-power slot must have positive power. Leading and trailing zero slots are allowed; internal zero-power slots are forbidden.

Expected count: exactly 608 unique schedules.

### C. Stepped, with internal pause

Enumerate every 12-slot vector over {0, 10, 20} with total power-slot sum 200, subject to this rule: at least one zero-power slot occurs strictly between the first and last positive-power slots.

Expected count: exactly 613 unique schedules.

The two stepped families are mutually exclusive and exhaustive partitions of the 1,221 vectors satisfying the shared stepped-grid energy constraint. A count mismatch invalidates the run. Every schedule in B and C is evaluated; neither family receives a manually selected subset.

## 5. Outcomes and selection

For each family and latent condition, evaluate every admissible schedule.

Primary outcome vector:
1. maximize terminal order x_f;
2. minimize peak-temperature proxy T_peak.

For descriptive single-schedule summaries, select lexicographically: maximize x_f; among values tied within absolute tolerance 1e-12, minimize T_peak; resolve remaining ties by schedule ID.

Also compute the full two-objective Pareto front for each family. Do not collapse the outcomes into an unreported scalar.

The decisive comparison is family C (pause) against family B (no pause). C Pareto-dominates B only if its selected result has x_f(C) >= x_f(B) - 1e-12 and T_peak(C) <= T_peak(B) + 1e-12, with at least one strict inequality beyond tolerance. Otherwise classify the result as `NO_PAUSE_DOMINANCE` or `TRADE_OFF` as applicable. Report the full Pareto-front relation as well as the selected-result classification.

## 6. Latent-term ablation and sensitivity

Run the complete three-family search independently at L0 and L1.

At each latent condition, run a full factorial 3^4 = 81 sensitivity grid, independently multiplying each of the following by {0.5, 1.0, 1.5}:
- crystallization_rate;
- melt_rate;
- crystallization_low;
- melt_threshold.

Keep latent_coefficient fixed at the relevant L0 or L1 value during each grid. Re-optimize all three schedule families in every scenario. Report all scenario classifications, not only aggregate percentages.

## 7. Numerical convergence

At the base parameter set, repeat the complete search for all three families at L0 and L1 using dt = 0.01, 0.005, and 0.0025.

Report selected schedule IDs and x_f/T_peak at each resolution. For each family and latent condition, selected IDs must remain unchanged. Absolute changes in x_f and T_peak between dt = 0.005 and dt = 0.0025 must each be <= 1e-3. Otherwise mark convergence failed. Do not change this threshold after execution.

## 8. Falsification and interpretation

The pause-specific model-level claim is supported only if the pause family C Pareto-dominates the no-pause stepped family B at L1 and also at L0. If C fails to dominate B at either condition, the general pause-benefit claim is not supported; report any condition-specific result without generalizing.

If B matches or outperforms C, the claim that the internal pause itself adds an advantage is falsified for that condition within this model and finite search space. A result in which B and C both outperform the rectangular pulse reference supports only a schedule-shaping effect, not a pause-specific effect.

The L0/L1 contrast indicates dependence on the latent term in this surrogate only. It does not establish whether a real material has, lacks, or quantitatively exhibits latent heat.

## 9. Numerical and provenance checks

Every run must report input energy, elapsed time, final temperature, peak-temperature proxy, exported heat, and energy-balance residual. Energy and horizon equality are constraints, not rounded display inferences.

The code must assert:
- exact schedule counts (6, 608, 613);
- uniqueness within each family;
- no overlap between stepped families;
- exact coverage of the 1,221 admissible stepped vectors;
- resource constraints for every schedule;
- finite outcomes and energy-balance residual magnitude <= 1e-9 for selected schedules.

Commit this protocol and its SHA-256 digest before CI executes the v0.3 search. Preserve raw outputs and source revision. Any change to equations, schedule spaces, objectives, thresholds, latent conditions, or sensitivity grid requires a new protocol version and digest.

## 10. Epistemic boundary

All parameters are dimensionless illustrative values. `latent_coefficient = 1.0` is not material-calibrated. The order variable is phenomenological, not measured crystallinity. No result establishes GST/PCM kinetics, physical thermal behavior, device energy savings, heat recovery, electrical resistance, electron scattering, or hardware feasibility. This is synthetic computation only.

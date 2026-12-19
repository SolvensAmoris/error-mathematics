# ACFI-001 — Protocol v0.1

## 1. Status and scope

**Status:** `ESPECIFICADO` (pilot exploratorio añadido; confirmación aún no preregistrada)  
**Execution class:** deterministic synthetic computation.  
**Physical status:** no physical execution, measurement, sample, or hardware.

The purpose is to test the auditability and accounting of phase-separated transitions before introducing material-specific parameters. This is not yet a materials-science simulation.

## 2. Research question

Given a fixed phenomenological thermal/state model, does a phased control schedule offer a different energy–time–terminal-state trade-off from a single-pulse reference, while both are evaluated against identical terminal criteria and the same energy ledger?

## 3. Hypotheses

- **H1 (confirmatory candidate):** At least one phased schedule fixed before its confirmatory run reaches the pilot-defined target (x_f \geq 0.60) and produces a lower peak-temperature proxy than the single-pulse reference at equal input energy. Elapsed time is reported as a separate trade-off.
- **H0:** No tested phased schedule satisfies both the terminal-state target and the lower-peak-temperature criterion at equal input energy.
- **H2 (accounting):** Every simulated run satisfies the discrete energy-balance identity within a numerical tolerance determined by the integration step.
- **H3 (phase auditability):** Each phase transition can be checked locally against explicit preconditions and postconditions; a failed transition is retained as a failure, not silently repaired.

H1 is not proof that phasing improves real devices. H0 is bounded by the preregistered schedule set and parameter set.

## 3A. Exploratory pilot boundary

The schedules returned by `demo()` are an exploratory pilot selected while checking whether the model enters its active state-transition window. They were not preregistered before the initial exploratory inspection and therefore do **not** constitute a confirmatory test of H1.

The pilot uses equal nominal input energy in both arms, but the phased arm has a longer elapsed time. Its target proxy (x_f>0.60) is descriptive for this pilot only. Any confirmatory test must freeze the schedule set, terminal criterion, parameter values, comparison rule, and exclusions in a new protocol version before running the comparison.

## 4. Synthetic system

The model uses:
- ambient temperature proxy (T_a);
- lumped temperature proxy (T);
- thermal capacity proxy (C);
- thermal conductance proxy (G);
- input power schedule (P(t));
- state fraction (x in [0,1]), interpreted only as a generic crystallinity-like order parameter;
- latent-heat coefficient (L), used phenomenologically.

All default values are dimensionless illustrative parameters. They are not fitted to GST, another PCM material, or any measured device.

The state variable (x) increases in a declared crystallization window and decreases above a declared melt threshold. The kinetics are intentionally simple and must not be described as predictive material kinetics.

## 5. Comparison arms

- **Reference:** one contiguous input pulse.
- **Phased:** multiple input segments separated by declared zero-power intervals.

Both arms use identical model parameters, integration step, initial state, ambient condition, and terminal-state criterion. Schedules must be specified before inspecting comparative outputs.

## 6. Outcomes

Primary:
1. terminal state proxy (x_f);
2. total input energy (E_{in});
3. exported heat (Q_{out});
4. elapsed simulated time;
5. energy-balance residual (r_E).

Secondary:
- peak temperature proxy;
- number of phase transitions;
- time spent in each declared regime.

No single scalar score may conceal trade-offs. Report the vector of outcomes.

## 7. Accounting identity

For the model update:
[
C(T_{k+1}-T_k)=P_kDelta t-G(T_k-T_a)Delta t+L(x_{k+1}-x_k).
]

Summed over a run:
[
C(T_f-T_0)=E_{in}-Q_{out}+L(x_f-x_0).
]

Define residual:
[
r_E=E_{in}-Q_{out}+L(x_f-x_0)-C(T_f-T_0).
]

The residual is a numerical/model bookkeeping check, not evidence of thermodynamic closure in a real device.

## 8. Controls and reproducibility

- Deterministic execution; no random seed required.
- Fixed parameter file and schedule definitions.
- Record source revision, Python version, parameters, schedule, and raw JSON output.
- Do not tune the phased schedule against a hidden or changing terminal criterion.
- Any parameter or model change creates a new protocol version and preserves prior outputs.

## 9. Falsification and stopping

- H2 fails if (|r_E|) exceeds the declared numerical tolerance.
- H3 fails if any transition is accepted without its declared precondition or if a failed transition is omitted from the record.
- H1 is unsupported for a tested schedule if it fails the terminal criterion or is dominated by the reference on all reported outcomes under the declared comparison rule.
- Stop and revise the model if numerical instability, unbounded state values, or an accounting discrepancy appears.

## 10. Interpretation boundary

A successful run means only that the synthetic model and its implementation produced the recorded outputs. A successful test suite means only that the tested software properties passed. Neither establishes:
- lower energy in a real PCM cell;
- reduced electron scattering or electrical resistance;
- recoverable heat in a fabricated chip;
- a practical transistor or memory architecture;
- a new physical law.

Material-specific work would require authoritative parameter sources, model validation, uncertainty analysis, and ultimately experimental data. Those activities are outside this software-only first stage.

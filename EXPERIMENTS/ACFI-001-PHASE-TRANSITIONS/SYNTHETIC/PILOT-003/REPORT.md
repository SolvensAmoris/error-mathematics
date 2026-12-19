# ACFI-001 v0.3 — Preregistered pause ablation and stepped controls

**Classification:** preregistered synthetic computation  
**Execution:** completed successfully in GitHub Actions  
**Physical execution:** none  
**Result status:** executed; the pause-family advantage is present in the base comparison but is not universal across the sensitivity grid.

## Provenance

- Workflow run: [50440466289](https://github.com/SolvensAmoris/error-mathematics/actions/runs/50440466289)
- Job: [155635251852](https://github.com/SolvensAmoris/error-mathematics/actions/runs/50440466289)
- Source revision: `fd0967f00f97c264d82c0d662d2607ae61b1bf1c`
- Runtime: CPython 3.12.16
- Unit tests: 14/14 passed
- Preregistration SHA-256 verified before execution: `adbb8d0a165d9b465305b21ff167ad2b0d9917557bff3e7ac5c68047648a78b9`
- Raw CI artifact: [acfi-001-v0.3-results.zip](https://github.com/SolvensAmoris/error-mathematics/actions/runs/50440466289/artifacts/17289804791)
- Raw artifact ZIP SHA-256: `f656a061ff0b8ec37e28e24cfe5b3f0daa2d9276aee5c07600c786c1ebb1f01a`

The archive was downloaded and its SHA-256 independently recomputed; it matches the digest reported by GitHub. The compact `RESULTS.json` records the CI output needed for review. The full raw JSON output remains available in the linked Actions artifact.

## Frozen search space and constraints

| Family | Admissible schedules |
|---|---:|
| Historical rectangular single pulse | 6 |
| Stepped, no internal pause | 608 |
| Stepped, with internal pause | 613 |
| Union of stepped families | 1,221 |

The two stepped families are disjoint and exhaust the 1,221 admissible stepped vectors. All searches use the same energy budget (40), horizon (2.4), 12 slots of 0.2, and maximum power (20). Power levels are 0, 10, and 20.

## 1. Base comparison: B against C

B = stepped schedule without internal pause. C = stepped schedule with internal pause.

| Latent coefficient | B terminal order | C terminal order | B peak proxy | C peak proxy | C reduction vs B |
|---:|---:|---:|---:|---:|---:|
| L0 = 0 | 0.729976 | 0.729976 | 3.739844 | 3.735940 | 0.1044% |
| L1 = 1 | 0.729976 | 0.729976 | 3.809357 | 3.805454 | 0.1025% |

**Selected-result criterion:** C dominates B at L0 and L1. Terminal order is equal; C has a lower peak-temperature proxy.

**Full Pareto-front criterion:** C's front dominates the entire B front at both L values. Each B front contains one point, and that point is dominated by the C-front point. These front-level results are reported separately from selected-result classification.

The improvement of C over B is small: about 0.003903 model units in peak proxy in both conditions. Against the rectangular single-pulse optimum, C reduces the peak proxy by 1.8771% at L0 and 1.6169% at L1, again at the same terminal-order proxy.

## 2. Sensitivity

The preregistered 81-scenario factorial grid was rerun independently at each latent condition.

| Latent coefficient | C dominates B | Trade-off | B dominates C | Tie |
|---:|---:|---:|---:|---:|
| L0 = 0 | 81/81 (100%) | 0 | 0 | 0 |
| L1 = 1 | 72/81 (88.9%) | 9/81 (11.1%) | 0 | 0 |

In all nine L1 trade-off scenarios, C has a higher terminal-order proxy **and** a higher peak-temperature proxy. Therefore, the base comparison is not universal over the declared parameter grid. The sensitivity result is mixed at L1, not a clean universal confirmation.

## 3. Numerical convergence

The search was repeated at `dt = 0.01`, `0.005`, and `0.0025`.

- Selected schedule IDs remained stable at L0 and L1.
- Convergence checks passed at both latent conditions.
- The largest finest-step delta among reported terminal-order and peak-temperature metrics is 0.000354354.
- Preregistered tolerance: 0.001.

**Convergence: PASSED.** This establishes numerical stability under the declared discretization check, not validity of the surrogate as a physical model.

## 4. Energy ledger and constraints

The selected base schedules use input energy approximately 40 and elapsed time approximately 2.4 in all three families. The largest absolute selected-run energy-balance residual in the base comparisons is approximately `2.84e-14`, consistent with floating-point roundoff.

## Epistemic classification

- Preregistration digest: **VERIFIED**.
- Software tests: **14/14 PASSED**.
- Frozen schedule search: **EXECUTED**.
- Base selected-result comparison C vs B: **C DOMINATES at L0 and L1**.
- Full Pareto-front comparison C vs B: **C DOMINATES the complete B front at L0 and L1**.
- Sensitivity: **81/81 dominance at L0; 72/81 dominance and 9/81 trade-offs at L1**.
- Numerical convergence: **PASSED**.
- Physical PCM behavior, material crystallinity, device performance, energy savings, or hardware claims: **NOT DEMONSTRATED**.

## Interpretation and limitation

The preregistered falsifier is not triggered in the base comparison: C dominates B at both L0 and L1, including at the full-front level. However, the sensitivity grid prevents a universal statement: at L1, nine scenarios are trade-offs in which C improves the order proxy while worsening the peak proxy.

A further causal limitation must remain explicit. The comparison is between two preregistered schedule families, not a matched pair differing only by the insertion of one zero-power slot. Their selected schedules differ in more than the presence of a pause. The result therefore supports a **family-level advantage within this finite search and surrogate**, not an isolated causal claim that a pause alone produces the reduction.

All parameters remain dimensionless and illustrative; L1 is uncalibrated, and the order parameter is phenomenological. The results are conditional on the unchanged v0.1 surrogate equations. No physical experiment was conducted.

The correct conclusion is narrow: **within the declared synthetic model, the pause-containing stepped family dominates the no-pause family in the base cases and in most sensitivity scenarios, but not all.**
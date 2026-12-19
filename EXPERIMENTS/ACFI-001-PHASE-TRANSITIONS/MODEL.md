# ACFI-001 — Mathematical model v0.1

## 1. State

The synthetic state is
[
S_k=(T_k,x_k,mathcal{L}_k),
]
where:
- (T_k) is a lumped temperature proxy;
- (x_kin[0,1]) is an order-parameter proxy;
- (mathcal{L}_k) is the cumulative ledger ((E_{in},Q_{out},t)).

This is not a complete microscopic state of a PCM cell. In particular, it omits spatial temperature gradients, nucleation, geometry, interfaces, electrical transport, stochastic switching, and device variability.

## 2. Input and transition

At each discrete step (k), the control supplies power (P_kgeq0) for duration (Delta t).

The state proxy changes according to a piecewise phenomenological rule:
- below the crystallization window: (x) is unchanged;
- inside the crystallization window and below the melt threshold: (x) approaches 1 at rate (k_c(1-x));
- at or above the melt threshold: (x) approaches 0 at rate (k_m x).

The update is clipped to ([0,1]). This clipping is a numerical safeguard, not a physical mechanism.

Thermal update:
[
T_{k+1}=T_k+rac{Delta t}{C}
left[P_k-G(T_k-T_a)+Lrac{x_{k+1}-x_k}{Delta t}ight].
]

The latent term is included only as a phenomenological coupling. Its sign follows the chosen convention: increasing (x) contributes heat; decreasing (x) absorbs heat.

## 3. Ledger

For each step:
[
Delta E_{in}=P_kDelta t,
qquad
Delta Q_{out}=G(T_k-T_a)Delta t.
]

The cumulative ledger records input and exported heat separately. It does not call all exported heat recoverable. No heat-recovery mechanism is modeled in v0.1.

The discrete balance residual is:
[
r_E=E_{in}-Q_{out}+L(x_f-x_0)-C(T_f-T_0).
]

## 4. Phase schedule as a DAG

The *control plan* may be represented as a finite directed acyclic graph:
[
	ext{INIT}ightarrow	ext{HEAT}ightarrow	ext{HOLD/RELAX}
ightarrow	ext{READINESS CHECK}ightarrow	ext{NEXT PHASE}.
]

This DAG represents the declared execution plan, not the full physical dynamics. Physical relaxation and recurrent processes may continue during a control interval. A cyclic physical process must not be made acyclic merely by drawing it as a DAG.

A time-unrolled event graph may represent repeated events with distinct indices, but that representation does not prove that the underlying dynamics are acyclic.

## 5. Candidate invariants and checks

- **Bounded state:** (0leq x_kleq1).
- **Nonnegative cumulative input:** (E_{in,k+1}geq E_{in,k}).
- **Nonnegative cumulative exported heat:** not guaranteed if the model permits (T<T_a); the implementation must either preserve signed heat flow or explicitly constrain the domain.
- **Energy balance:** (|r_E|leqarepsilon_E), with tolerance set from numerical precision and step size.

An invariant claim must state its transformation class and domain. These checks are properties of the declared surrogate only.

## 6. Model limitations

The model is a deliberately small accounting sandbox. It is not a validated PCM constitutive model, does not predict switching thresholds for any material, and cannot support device-level energy claims. The parameter values in the initial script are illustrative and dimensionless.

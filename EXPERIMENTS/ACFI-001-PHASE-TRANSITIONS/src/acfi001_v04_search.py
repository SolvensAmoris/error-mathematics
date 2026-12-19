#!/usr/bin/env python3
"""ACFI-001 v0.4 paired rest-position ablation.

The v0.1 dimensionless simulator equations are unchanged. This script compares
each v0.3 internal-rest schedule with paired front-rest and tail-rest controls.
"""
from __future__ import annotations

from dataclasses import replace
import itertools
import json
import math
from typing import Any

from acfi001_sim import Parameters, Segment, simulate
from acfi001_v03_search import (
    BASE_PARAMETERS,
    ENERGY_BUDGET,
    HORIZON,
    LATENT_LEVELS,
    SLOT_COUNT,
    SLOT_DURATION,
    SENSITIVITY_FACTORS,
    SENSITIVITY_FIELDS,
    build_stepped_schedules,
)

PAIR_EPSILON = 1e-12
MATERIAL_PEAK_DELTA = 1e-3
ENERGY_TOLERANCE = 1e-12
RESIDUAL_TOLERANCE = 1e-9
SUPPORT_FRACTION = 0.75
FALSIFICATION_FRACTION = 0.50
CONVERGENCE_TOLERANCE = 1e-3


def has_internal_zero(sequence: list[float]) -> bool:
    active = [i for i, power in enumerate(sequence) if power > 0.0]
    return any(sequence[i] == 0.0 for i in range(active[0] + 1, active[-1]))


def move_zeros_to_tail(sequence: list[float]) -> list[float]:
    """T(c): retain active-slot order and move all zero slots to the tail."""
    active = [power for power in sequence if power > 0.0]
    rests = [power for power in sequence if power == 0.0]
    return active + rests


def move_zeros_to_lead(sequence: list[float]) -> list[float]:
    """L(c): retain active-slot order and move all zero slots to the head."""
    rests = [power for power in sequence if power == 0.0]
    active = [power for power in sequence if power > 0.0]
    return rests + active


def build_paired_schedules() -> list[dict[str, Any]]:
    """Build all 613 I/T/L triplets without selecting or deduplicating pairs."""
    _, source = build_stepped_schedules()
    if len(source) != 613:
        raise RuntimeError(f"Expected 613 source schedules, got {len(source)}")

    pairs = []
    for source_id, internal in source:
        tail = move_zeros_to_tail(internal)
        lead = move_zeros_to_lead(internal)
        pairs.append({
            "source_id": source_id,
            "I": (f"I__{source_id}", list(internal)),
            "T": (f"T__{source_id}", tail),
            "L": (f"L__{source_id}", lead),
        })
    validate_paired_schedules(pairs)
    return pairs


def validate_paired_schedules(pairs: list[dict[str, Any]]) -> None:
    if len(pairs) != 613:
        raise AssertionError(f"Expected 613 paired source schedules, got {len(pairs)}")
    source_ids = [pair["source_id"] for pair in pairs]
    if len(set(source_ids)) != 613:
        raise AssertionError("Source schedule IDs are not unique")

    for pair in pairs:
        internal = pair["I"][1]
        tail = pair["T"][1]
        lead = pair["L"][1]
        if not has_internal_zero(internal):
            raise AssertionError(f"{pair['source_id']} is not an internal-rest schedule")
        if not math.isclose(
            sum(internal) * SLOT_DURATION,
            ENERGY_BUDGET,
            rel_tol=0.0,
            abs_tol=ENERGY_TOLERANCE,
        ):
            raise AssertionError(f"{pair['source_id']} violates the energy budget")
        if len(internal) != SLOT_COUNT:
            raise AssertionError(f"{pair['source_id']} changed slot count")
        for label, transformed in (("T", tail), ("L", lead)):
            if len(transformed) != SLOT_COUNT:
                raise AssertionError(f"{label} changed slot count")
            if has_internal_zero(transformed):
                raise AssertionError(f"{label} remains internally paused")
            if sorted(transformed) != sorted(internal):
                raise AssertionError(f"{label} changed the power multiset")
            if [x for x in transformed if x > 0.0] != [
                x for x in internal if x > 0.0
            ]:
                raise AssertionError(f"{label} changed active-slot relative order")
            if sum(transformed.count(x) for x in (0.0,)) != internal.count(0.0):
                raise AssertionError(f"{label} changed the number of rests")
            if not math.isclose(
                sum(transformed) * SLOT_DURATION,
                ENERGY_BUDGET,
                rel_tol=0.0,
                abs_tol=ENERGY_TOLERANCE,
            ):
                raise AssertionError(f"{label} changed energy")
            if not math.isclose(
                len(transformed) * SLOT_DURATION,
                HORIZON,
                rel_tol=0.0,
                abs_tol=ENERGY_TOLERANCE,
            ):
                raise AssertionError(f"{label} changed horizon")


def evaluate_schedule(
    schedule: tuple[str, list[float]],
    parameters: Parameters,
    dt: float,
    include_step_ledger: bool = False,
) -> dict[str, Any]:
    schedule_id, sequence = schedule
    segments = [
        Segment(name=f"slot_{index:02d}", duration=SLOT_DURATION, power=power)
        for index, power in enumerate(sequence)
    ]
    result = simulate(
        segments,
        params=replace(parameters, dt=dt),
        include_step_ledger=include_step_ledger,
    )
    metrics = {
        "terminal_order": result["final_state"]["order"],
        "final_temperature": result["final_state"]["temperature"],
        "peak_temperature": result["ledger"]["peak_temperature"],
        "input_energy": result["ledger"]["input_energy"],
        "exported_heat_signed": result["ledger"]["exported_heat_signed"],
        "elapsed_time": result["ledger"]["elapsed_time"],
        "energy_balance_residual": result["ledger"]["energy_balance_residual"],
    }
    row = {"id": schedule_id, "power_slots": sequence, "metrics": metrics}
    if include_step_ledger:
        row["step_ledger"] = result["step_ledger"]
    return row


def select_best(rows: list[dict[str, Any]]) -> dict[str, Any]:
    if not rows:
        raise ValueError("Cannot select from an empty arm")
    best_order = max(row["metrics"]["terminal_order"] for row in rows)
    order_ties = [
        row for row in rows
        if best_order - row["metrics"]["terminal_order"] <= PAIR_EPSILON
    ]
    best_peak = min(row["metrics"]["peak_temperature"] for row in order_ties)
    peak_ties = [
        row for row in order_ties
        if row["metrics"]["peak_temperature"] - best_peak <= PAIR_EPSILON
    ]
    return min(peak_ties, key=lambda row: row["id"])


def paired_metrics(internal: dict[str, Any], control: dict[str, Any]) -> dict[str, Any]:
    delta_peak = (
        internal["metrics"]["peak_temperature"]
        - control["metrics"]["peak_temperature"]
    )
    delta_order = (
        internal["metrics"]["terminal_order"]
        - control["metrics"]["terminal_order"]
    )
    improvement = (
        delta_peak <= -MATERIAL_PEAK_DELTA
        and delta_order >= -PAIR_EPSILON
    )
    return {
        "internal_id": internal["id"],
        "control_id": control["id"],
        "delta_peak_internal_minus_control": delta_peak,
        "delta_order_internal_minus_control": delta_order,
        "material_improvement": improvement,
    }


def summarize_pairwise(
    internal_rows: list[dict[str, Any]],
    control_rows: list[dict[str, Any]],
) -> dict[str, Any]:
    if len(internal_rows) != len(control_rows):
        raise AssertionError("Paired arms have different lengths")
    pairs = [
        paired_metrics(i, c)
        for i, c in zip(internal_rows, control_rows)
    ]
    improvements = sum(item["material_improvement"] for item in pairs)
    return {
        "pair_count": len(pairs),
        "material_improvement_count": improvements,
        "material_improvement_fraction": improvements / len(pairs),
        "pairs": pairs,
    }


def best_internal_beats_controls(
    best_i: dict[str, Any],
    best_t: dict[str, Any],
    best_l: dict[str, Any],
) -> dict[str, Any]:
    comparisons = {}
    for label, control in (("T", best_t), ("L", best_l)):
        comparisons[label] = {
            "internal_peak_strictly_lower": (
                best_i["metrics"]["peak_temperature"]
                < control["metrics"]["peak_temperature"] - PAIR_EPSILON
            ),
            "internal_order_not_lower": (
                best_i["metrics"]["terminal_order"]
                >= control["metrics"]["terminal_order"] - PAIR_EPSILON
            ),
            "internal_beats_control": (
                best_i["metrics"]["peak_temperature"]
                < control["metrics"]["peak_temperature"] - PAIR_EPSILON
                and best_i["metrics"]["terminal_order"]
                >= control["metrics"]["terminal_order"] - PAIR_EPSILON
            ),
            "control_matches_or_beats_internal": (
                control["metrics"]["peak_temperature"]
                <= best_i["metrics"]["peak_temperature"] + PAIR_EPSILON
                and control["metrics"]["terminal_order"]
                >= best_i["metrics"]["terminal_order"] - PAIR_EPSILON
            ),
        }
    return comparisons


def run_condition(
    pairs: list[dict[str, Any]],
    parameters: Parameters,
    dt: float,
    include_diagnostics: bool = False,
    include_pair_records: bool = False,
) -> dict[str, Any]:
    arms: dict[str, list[dict[str, Any]]] = {"I": [], "T": [], "L": []}
    for pair in pairs:
        for arm in ("I", "T", "L"):
            arms[arm].append(
                evaluate_schedule(
                    pair[arm],
                    parameters,
                    dt,
                    include_step_ledger=include_diagnostics,
                )
            )

    for arm_rows in arms.values():
        for row in arm_rows:
            metrics = row["metrics"]
            if not math.isclose(
                metrics["input_energy"], ENERGY_BUDGET, rel_tol=0.0, abs_tol=1e-10
            ):
                raise AssertionError(f"{row['id']} violates input-energy constraint")
            if not math.isclose(
                metrics["elapsed_time"], HORIZON, rel_tol=0.0, abs_tol=1e-10
            ):
                raise AssertionError(f"{row['id']} violates horizon constraint")
            if abs(metrics["energy_balance_residual"]) > RESIDUAL_TOLERANCE:
                raise AssertionError(f"{row['id']} energy ledger does not close")
            if not all(math.isfinite(value) for value in metrics.values()):
                raise AssertionError(f"{row['id']} has non-finite metrics")

    paired_it = summarize_pairwise(arms["I"], arms["T"])
    paired_il = summarize_pairwise(arms["I"], arms["L"])
    best = {arm: select_best(rows) for arm, rows in arms.items()}
    best_comparison = best_internal_beats_controls(
        best["I"], best["T"], best["L"]
    )
    support_it = (
        paired_it["material_improvement_fraction"] >= SUPPORT_FRACTION
    )
    support_il = (
        paired_il["material_improvement_fraction"] >= SUPPORT_FRACTION
    )
    support_joint = (
        support_it
        and support_il
        and best_comparison["T"]["internal_beats_control"]
        and best_comparison["L"]["internal_beats_control"]
    )
    falsified = (
        paired_it["material_improvement_fraction"] < FALSIFICATION_FRACTION
        or paired_il["material_improvement_fraction"] < FALSIFICATION_FRACTION
        or best_comparison["T"]["control_matches_or_beats_internal"]
        or best_comparison["L"]["control_matches_or_beats_internal"]
    )

    output = {
        "paired_I_vs_T": {
            key: value for key, value in paired_it.items() if key != "pairs"
        },
        "paired_I_vs_L": {
            key: value for key, value in paired_il.items() if key != "pairs"
        },
        "best_by_arm": {
            arm: {
                "id": row["id"],
                "power_slots": row["power_slots"],
                "metrics": row["metrics"],
            }
            for arm, row in best.items()
        },
        "best_schedule_comparison": best_comparison,
        "support": {
            "I_vs_T": support_it,
            "I_vs_L": support_il,
            "joint": support_joint,
        },
        "falsification_rule_triggered": falsified,
    }
    if include_pair_records:
        output["pairwise_records"] = {
            "I_vs_T": paired_it["pairs"],
            "I_vs_L": paired_il["pairs"],
        }
    if include_diagnostics and support_joint:
        output["mechanism_diagnostics_L1"] = build_mechanism_diagnostics(
            arms, pairs
        )
    return output


def build_mechanism_diagnostics(
    arms: dict[str, list[dict[str, Any]]],
    pairs: list[dict[str, Any]],
) -> dict[str, Any]:
    """Descriptive ledger summaries for all 613 L1 matched triplets."""
    pair_records = []
    for index, pair in enumerate(pairs):
        record: dict[str, Any] = {"source_id": pair["source_id"]}
        for arm in ("I", "T", "L"):
            row = arms[arm][index]
            steps = row["step_ledger"]
            rest_steps = [step for step in steps if step["power"] == 0.0]
            active_steps = [step for step in steps if step["power"] > 0.0]
            peak_step = max(
                steps,
                key=lambda step: step["temperature_after"],
            )
            record[arm] = {
                "id": row["id"],
                "exported_heat_during_rest_signed": sum(
                    step["exported_heat_signed"] for step in rest_steps
                ),
                "exported_heat_during_active_signed": sum(
                    step["exported_heat_signed"] for step in active_steps
                ),
                "peak_time": peak_step["time_end"],
                "peak_slot_index": peak_step["segment_index"],
                "peak_slot_type": (
                    "REST" if peak_step["power"] == 0.0 else "ACTIVE"
                ),
                "order_change_during_rest": (
                    sum(step["order_after"] - step["order_before"] for step in rest_steps)
                ),
            }
        pair_records.append(record)
    return {
        "classification": "DESCRIPTIVE_NOT_CONFIRMATORY",
        "pair_count": len(pair_records),
        "per_pair": pair_records,
    }


def run_sensitivity(pairs: list[dict[str, Any]], latent: float) -> dict[str, Any]:
    scenarios = []
    support_count = 0
    falsified_count = 0
    for factors in itertools.product(SENSITIVITY_FACTORS, repeat=4):
        overrides = {
            field: getattr(BASE_PARAMETERS, field) * factor
            for field, factor in zip(SENSITIVITY_FIELDS, factors)
        }
        parameters = replace(
            BASE_PARAMETERS,
            latent_coefficient=latent,
            **overrides,
        )
        result = run_condition(pairs, parameters, BASE_PARAMETERS.dt)
        if result["support"]["joint"]:
            support_count += 1
        if result["falsification_rule_triggered"]:
            falsified_count += 1
        scenarios.append({
            "factors": dict(zip(SENSITIVITY_FIELDS, factors)),
            "paired_I_vs_T": result["paired_I_vs_T"],
            "paired_I_vs_L": result["paired_I_vs_L"],
            "best_schedule_comparison": result["best_schedule_comparison"],
            "support": result["support"],
            "falsification_rule_triggered": result["falsification_rule_triggered"],
        })
    return {
        "scenario_count": len(scenarios),
        "joint_support_count": support_count,
        "joint_support_fraction": support_count / len(scenarios),
        "falsification_trigger_count": falsified_count,
        "scenarios": scenarios,
    }


def run_analysis() -> dict[str, Any]:
    pairs = build_paired_schedules()
    base_by_latent: dict[str, Any] = {}
    convergence_runs: dict[str, Any] = {}
    convergence_checks: dict[str, Any] = {}
    sensitivity_by_latent: dict[str, Any] = {}

    for latent in LATENT_LEVELS:
        runs = []
        for dt in (0.01, 0.005, 0.0025):
            parameters = replace(
                BASE_PARAMETERS,
                latent_coefficient=latent,
            )
            runs.append({
                "dt": dt,
                **run_condition(
                    pairs,
                    parameters,
                    dt,
                    include_pair_records=(dt == 0.01),
                ),
            })
        convergence_runs[str(latent)] = runs
        base_by_latent[str(latent)] = runs[0]

        stable_ids = all(
            run["best_by_arm"][arm]["id"]
            == runs[0]["best_by_arm"][arm]["id"]
            for run in runs
            for arm in ("I", "T", "L")
        )
        finest, previous = runs[-1], runs[-2]
        deltas = {}
        for arm in ("I", "T", "L"):
            for metric in ("terminal_order", "peak_temperature"):
                deltas[f"{arm}.{metric}"] = abs(
                    finest["best_by_arm"][arm]["metrics"][metric]
                    - previous["best_by_arm"][arm]["metrics"][metric]
                )
        convergence_checks[str(latent)] = {
            "selected_ids_stable": stable_ids,
            "finest_step_deltas": deltas,
            "converged": stable_ids and all(
                value <= CONVERGENCE_TOLERANCE for value in deltas.values()
            ),
        }
        sensitivity_by_latent[str(latent)] = run_sensitivity(pairs, latent)

    # Diagnostic ledger is descriptive only and does not feed the decision rules.
    l1 = 1.0
    l1_base = run_condition(
        pairs,
        replace(BASE_PARAMETERS, latent_coefficient=l1),
        BASE_PARAMETERS.dt,
        include_diagnostics=True,
    )
    if l1_base["support"]["joint"]:
        base_by_latent[str(l1)]["mechanism_diagnostics_L1"] = (
            l1_base["mechanism_diagnostics_L1"]
        )
    else:
        base_by_latent[str(l1)]["mechanism_diagnostics_L1"] = {
            "status": "NOT_COMPUTED_BECAUSE_SUPPORT_JOINT_FAILED",
            "classification": "DESCRIPTIVE_NOT_CONFIRMATORY",
        }

    base_falsified = any(
        base_by_latent[str(latent)]["falsification_rule_triggered"]
        for latent in LATENT_LEVELS
    )
    both_base_supported = all(
        base_by_latent[str(latent)]["support"]["joint"]
        for latent in LATENT_LEVELS
    )
    sensitivity_support_count = sum(
        sensitivity_by_latent[str(latent)]["joint_support_count"]
        for latent in LATENT_LEVELS
    )
    sensitivity_total = sum(
        sensitivity_by_latent[str(latent)]["scenario_count"]
        for latent in LATENT_LEVELS
    )
    # Global rule: at least 75% of the 81 scenarios at each latent condition.
    sensitivity_support_ok = all(
        sensitivity_by_latent[str(latent)]["joint_support_fraction"]
        >= SUPPORT_FRACTION
        for latent in LATENT_LEVELS
    )
    if base_falsified:
        global_result = "FALSIFIED"
    elif both_base_supported and sensitivity_support_ok:
        global_result = "SUPPORTED"
    else:
        global_result = "INCONCLUSIVE"

    return {
        "experiment_id": "ACFI-001",
        "protocol_version": "0.4",
        "classification": "PREREGISTERED_SYNTHETIC_COMPUTATION",
        "physical_execution": False,
        "source_schedule_count": len(pairs),
        "pair_count_I_T": len(pairs),
        "pair_count_I_L": len(pairs),
        "resource_constraints": {
            "energy_budget": ENERGY_BUDGET,
            "horizon": HORIZON,
            "slot_count": SLOT_COUNT,
            "slot_duration": SLOT_DURATION,
            "max_power": 20.0,
            "latent_conditions": list(LATENT_LEVELS),
        },
        "decision_rules": {
            "material_peak_delta": MATERIAL_PEAK_DELTA,
            "order_preservation_tolerance": PAIR_EPSILON,
            "support_fraction": SUPPORT_FRACTION,
            "falsification_fraction": FALSIFICATION_FRACTION,
            "convergence_tolerance": CONVERGENCE_TOLERANCE,
            "global_result": global_result,
            "sensitivity_support_count_across_both_latent_grids": sensitivity_support_count,
            "sensitivity_scenario_total_across_both_latent_grids": sensitivity_total,
        },
        "base_comparison_by_latent_condition": base_by_latent,
        "sensitivity_by_latent_condition": sensitivity_by_latent,
        "convergence": {
            "runs": convergence_runs,
            "checks": convergence_checks,
        },
        "limitations": [
            "Dimensionless illustrative parameters; not calibrated to a material.",
            "The order parameter is phenomenological, not measured crystallinity.",
            "The comparison tests rest position, not rest versus absence of rest.",
            "The operators preserve the active-power sequence but change its absolute time positions.",
            "The result is conditional on the unchanged v0.1 surrogate equations.",
            "No physical material, device, energy-saving, heat-recovery, or hardware claim.",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run_analysis(), indent=2, sort_keys=True))

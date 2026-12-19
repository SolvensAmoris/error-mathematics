#!/usr/bin/env python3
"""ACFI-001 v0.2 finite schedule search and preregistered sensitivity analysis.

This is a dimensionless synthetic computation using the v0.1 surrogate.
It is not a material-calibrated PCM model.
"""
from __future__ import annotations

from dataclasses import replace
import itertools
import json
import math
from typing import Any

from acfi001_sim import Parameters, Segment, simulate

SLOT_DURATION = 0.2
SLOT_COUNT = 12
HORIZON = SLOT_DURATION * SLOT_COUNT
ENERGY_BUDGET = 40.0
MAX_POWER = 20.0
POWER_LEVELS = (0.0, 10.0, 20.0)
EPSILON = 1e-12
BASE_PARAMETERS = Parameters(dt=0.01)
SENSITIVITY_FACTORS = (0.5, 1.0, 1.5)
SENSITIVITY_FIELDS = (
    "crystallization_rate",
    "melt_rate",
    "crystallization_low",
    "melt_threshold",
)


def build_single_pulse_schedules() -> list[tuple[str, list[float]]]:
    """Enumerate exactly six constant-power rectangular pulses."""
    schedules: list[tuple[str, list[float]]] = []
    for active_slots in (10, 11, 12):
        duration = active_slots * SLOT_DURATION
        power = ENERGY_BUDGET / duration
        for start in range(SLOT_COUNT - active_slots + 1):
            sequence = (
                [0.0] * start
                + [power] * active_slots
                + [0.0] * (SLOT_COUNT - start - active_slots)
            )
            schedules.append((f"single_n{active_slots}_start{start}", sequence))
    return schedules


def build_phased_schedules() -> list[tuple[str, list[float]]]:
    """Enumerate all admissible 12-slot schedules in the frozen finite set."""
    schedules = []
    for sequence_tuple in itertools.product(POWER_LEVELS, repeat=SLOT_COUNT):
        sequence = list(sequence_tuple)
        energy = sum(sequence) * SLOT_DURATION
        if not math.isclose(energy, ENERGY_BUDGET, rel_tol=0.0, abs_tol=EPSILON):
            continue
        has_internal_rest = any(
            power == 0.0
            and any(value > 0.0 for value in sequence[:index])
            and any(value > 0.0 for value in sequence[index + 1 :])
            for index, power in enumerate(sequence)
        )
        if has_internal_rest:
            schedule_id = "phased_" + "-".join(str(int(value)) for value in sequence)
            schedules.append((schedule_id, sequence))
    return schedules


def evaluate_schedule(
    schedule_id: str,
    sequence: list[float],
    parameters: Parameters,
    dt: float,
) -> dict[str, Any]:
    segments = [
        Segment(name=f"slot_{index:02d}", duration=SLOT_DURATION, power=power)
        for index, power in enumerate(sequence)
    ]
    result = simulate(segments, params=replace(parameters, dt=dt))
    return {
        "id": schedule_id,
        "power_slots": sequence,
        "metrics": {
            "terminal_order": result["final_state"]["order"],
            "final_temperature": result["final_state"]["temperature"],
            "peak_temperature": result["ledger"]["peak_temperature"],
            "input_energy": result["ledger"]["input_energy"],
            "exported_heat_signed": result["ledger"]["exported_heat_signed"],
            "elapsed_time": result["ledger"]["elapsed_time"],
            "energy_balance_residual": result["ledger"]["energy_balance_residual"],
        },
    }


def evaluate_arm(
    schedules: list[tuple[str, list[float]]],
    parameters: Parameters,
    dt: float,
) -> list[dict[str, Any]]:
    return [
        evaluate_schedule(schedule_id, sequence, parameters, dt)
        for schedule_id, sequence in schedules
    ]


def select_lexicographic_best(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Maximize terminal order, then minimize peak temperature, then ID."""
    max_order = max(row["metrics"]["terminal_order"] for row in rows)
    order_ties = [
        row for row in rows
        if max_order - row["metrics"]["terminal_order"] <= EPSILON
    ]
    min_peak = min(row["metrics"]["peak_temperature"] for row in order_ties)
    peak_ties = [
        row for row in order_ties
        if row["metrics"]["peak_temperature"] - min_peak <= EPSILON
    ]
    return min(peak_ties, key=lambda row: row["id"])


def pareto_front(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Return non-dominated schedules for maximize(order), minimize(peak)."""
    front = []
    for candidate in rows:
        x = candidate["metrics"]["terminal_order"]
        peak = candidate["metrics"]["peak_temperature"]
        dominated = False
        for other in rows:
            if other is candidate:
                continue
            ox = other["metrics"]["terminal_order"]
            op = other["metrics"]["peak_temperature"]
            weakly_better = ox >= x - EPSILON and op <= peak + EPSILON
            strictly_better = ox > x + EPSILON or op < peak - EPSILON
            if weakly_better and strictly_better:
                dominated = True
                break
        if not dominated:
            front.append(candidate)
    return sorted(
        front,
        key=lambda row: (
            -row["metrics"]["terminal_order"],
            row["metrics"]["peak_temperature"],
            row["id"],
        ),
    )


def classify_comparison(
    phased: dict[str, Any], single: dict[str, Any]
) -> str:
    px = phased["metrics"]["terminal_order"]
    sx = single["metrics"]["terminal_order"]
    pp = phased["metrics"]["peak_temperature"]
    sp = single["metrics"]["peak_temperature"]
    phased_dominates = (
        px >= sx - EPSILON
        and pp <= sp + EPSILON
        and (px > sx + EPSILON or pp < sp - EPSILON)
    )
    single_dominates = (
        sx >= px - EPSILON
        and sp <= pp + EPSILON
        and (sx > px + EPSILON or sp < pp - EPSILON)
    )
    if phased_dominates:
        return "PHASED_DOMINATES"
    if single_dominates:
        return "SINGLE_PULSE_DOMINATES"
    if abs(px - sx) <= EPSILON and abs(pp - sp) <= EPSILON:
        return "TIE"
    return "TRADE_OFF"


def _base_comparison(dt: float) -> dict[str, Any]:
    single_schedules = build_single_pulse_schedules()
    phased_schedules = build_phased_schedules()
    single_rows = evaluate_arm(single_schedules, BASE_PARAMETERS, dt)
    phased_rows = evaluate_arm(phased_schedules, BASE_PARAMETERS, dt)
    single_best = select_lexicographic_best(single_rows)
    phased_best = select_lexicographic_best(phased_rows)
    return {
        "dt": dt,
        "single_pulse_best": single_best,
        "phased_best": phased_best,
        "comparison": classify_comparison(phased_best, single_best),
        "single_pulse_pareto_front": pareto_front(single_rows),
        "phased_pareto_front": pareto_front(phased_rows),
    }


def run_sensitivity(
    single_schedules: list[tuple[str, list[float]]],
    phased_schedules: list[tuple[str, list[float]]],
) -> dict[str, Any]:
    scenarios = []
    counts: dict[str, int] = {}
    for factors in itertools.product(SENSITIVITY_FACTORS, repeat=4):
        overrides = {
            field: getattr(BASE_PARAMETERS, field) * factor
            for field, factor in zip(SENSITIVITY_FIELDS, factors)
        }
        parameters = replace(BASE_PARAMETERS, **overrides)
        single_best = select_lexicographic_best(
            evaluate_arm(single_schedules, parameters, BASE_PARAMETERS.dt)
        )
        phased_best = select_lexicographic_best(
            evaluate_arm(phased_schedules, parameters, BASE_PARAMETERS.dt)
        )
        classification = classify_comparison(phased_best, single_best)
        counts[classification] = counts.get(classification, 0) + 1
        scenarios.append({
            "factors": dict(zip(SENSITIVITY_FIELDS, factors)),
            "classification": classification,
            "single_pulse": single_best,
            "phased": phased_best,
        })
    return {
        "factor_levels": list(SENSITIVITY_FACTORS),
        "fields_varied_independently": list(SENSITIVITY_FIELDS),
        "scenario_count": len(scenarios),
        "classification_counts": counts,
        "scenarios": scenarios,
    }


def run_analysis() -> dict[str, Any]:
    single_schedules = build_single_pulse_schedules()
    phased_schedules = build_phased_schedules()
    if len(single_schedules) != 6 or len(phased_schedules) != 613:
        raise RuntimeError(
            "Frozen schedule-space count mismatch: "
            f"single={len(single_schedules)}, phased={len(phased_schedules)}"
        )

    base = _base_comparison(BASE_PARAMETERS.dt)
    convergence = [
        _base_comparison(dt)
        for dt in (0.01, 0.005, 0.0025)
    ]
    finest = convergence[-1]
    previous = convergence[-2]
    convergence_checks = {
        "single_schedule_id_stable": all(
            row["single_pulse_best"]["id"]
            == convergence[0]["single_pulse_best"]["id"]
            for row in convergence
        ),
        "phased_schedule_id_stable": all(
            row["phased_best"]["id"] == convergence[0]["phased_best"]["id"]
            for row in convergence
        ),
        "single_order_delta_finest": abs(
            finest["single_pulse_best"]["metrics"]["terminal_order"]
            - previous["single_pulse_best"]["metrics"]["terminal_order"]
        ),
        "single_peak_delta_finest": abs(
            finest["single_pulse_best"]["metrics"]["peak_temperature"]
            - previous["single_pulse_best"]["metrics"]["peak_temperature"]
        ),
        "phased_order_delta_finest": abs(
            finest["phased_best"]["metrics"]["terminal_order"]
            - previous["phased_best"]["metrics"]["terminal_order"]
        ),
        "phased_peak_delta_finest": abs(
            finest["phased_best"]["metrics"]["peak_temperature"]
            - previous["phased_best"]["metrics"]["peak_temperature"]
        ),
    }
    convergence_checks["converged"] = (
        convergence_checks["single_schedule_id_stable"]
        and convergence_checks["phased_schedule_id_stable"]
        and all(
            convergence_checks[key] <= 1e-3
            for key in (
                "single_order_delta_finest",
                "single_peak_delta_finest",
                "phased_order_delta_finest",
                "phased_peak_delta_finest",
            )
        )
    )

    sensitivity = run_sensitivity(single_schedules, phased_schedules)
    return {
        "experiment_id": "ACFI-001",
        "protocol_version": "0.2",
        "classification": "PREREGISTERED_SYNTHETIC_COMPUTATION",
        "physical_execution": False,
        "resource_constraints": {
            "horizon": HORIZON,
            "energy_budget": ENERGY_BUDGET,
            "max_power": MAX_POWER,
            "slot_duration": SLOT_DURATION,
            "slot_count": SLOT_COUNT,
            "power_levels_phased": list(POWER_LEVELS),
        },
        "schedule_space": {
            "single_pulse_count": len(single_schedules),
            "phased_count": len(phased_schedules),
        },
        "base_comparison": base,
        "convergence": {
            "runs": convergence,
            "checks": convergence_checks,
        },
        "sensitivity": sensitivity,
        "limitations": [
            "Dimensionless illustrative parameters; no material calibration.",
            "The order parameter is phenomenological, not measured crystallinity.",
            "The search is exhaustive only over the preregistered finite schedule spaces.",
            "The result is conditional on the v0.1 surrogate equations.",
            "No physical material, device, electrical resistance, or electron-scattering claim.",
        ],
    }


if __name__ == "__main__":
    output = run_analysis()
    print(json.dumps(output, indent=2, sort_keys=True))

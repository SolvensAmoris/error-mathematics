#!/usr/bin/env python3
"""ACFI-001 v0.3 pause ablation and matched stepped-schedule controls.

Synthetic computation in the unchanged dimensionless v0.1 surrogate.
"""
from __future__ import annotations

from dataclasses import replace
import itertools
import json
import math
from typing import Any

from acfi001_sim import Parameters, Segment, simulate
from acfi001_v02_search import build_single_pulse_schedules

SLOT_DURATION = 0.2
SLOT_COUNT = 12
HORIZON = SLOT_DURATION * SLOT_COUNT
ENERGY_BUDGET = 40.0
MAX_POWER = 20.0
POWER_LEVELS = (0.0, 10.0, 20.0)
EPSILON = 1e-12
RESIDUAL_TOLERANCE = 1e-9
BASE_PARAMETERS = Parameters(dt=0.01)
LATENT_LEVELS = (0.0, 1.0)
SENSITIVITY_FACTORS = (0.5, 1.0, 1.5)
SENSITIVITY_FIELDS = (
    "crystallization_rate",
    "melt_rate",
    "crystallization_low",
    "melt_threshold",
)


def _has_internal_zero(sequence: list[float]) -> bool:
    active = [i for i, power in enumerate(sequence) if power > 0.0]
    return any(sequence[i] == 0.0 for i in range(active[0] + 1, active[-1]))


def build_stepped_schedules() -> tuple[
    list[tuple[str, list[float]]], list[tuple[str, list[float]]]
]:
    no_pause = []
    with_pause = []
    for values in itertools.product(POWER_LEVELS, repeat=SLOT_COUNT):
        sequence = list(values)
        if not math.isclose(
            sum(sequence) * SLOT_DURATION,
            ENERGY_BUDGET,
            rel_tol=0.0,
            abs_tol=EPSILON,
        ):
            continue
        schedule_id = "stepped_" + "-".join(str(int(v)) for v in sequence)
        if _has_internal_zero(sequence):
            with_pause.append((schedule_id, sequence))
        else:
            no_pause.append((schedule_id, sequence))
    return no_pause, with_pause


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


def select_best(rows: list[dict[str, Any]]) -> dict[str, Any]:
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
            if (
                ox >= x - EPSILON
                and op <= peak + EPSILON
                and (ox > x + EPSILON or op < peak - EPSILON)
            ):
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


def dominates(a: dict[str, Any], b: dict[str, Any]) -> bool:
    ax, ap = a["metrics"]["terminal_order"], a["metrics"]["peak_temperature"]
    bx, bp = b["metrics"]["terminal_order"], b["metrics"]["peak_temperature"]
    return (
        ax >= bx - EPSILON
        and ap <= bp + EPSILON
        and (ax > bx + EPSILON or ap < bp - EPSILON)
    )


def classify(a: dict[str, Any], b: dict[str, Any]) -> str:
    if dominates(a, b):
        return "PAUSE_DOMINATES"
    if dominates(b, a):
        return "NO_PAUSE_DOMINATES"
    if (
        abs(a["metrics"]["terminal_order"] - b["metrics"]["terminal_order"])
        <= EPSILON
        and abs(a["metrics"]["peak_temperature"] - b["metrics"]["peak_temperature"])
        <= EPSILON
    ):
        return "TIE"
    return "TRADE_OFF"


def front_relation(
    candidate_front: list[dict[str, Any]],
    reference_front: list[dict[str, Any]],
) -> dict[str, Any]:
    """Whether every reference-front point is dominated by a candidate-front point."""
    dominated_ids = []
    undominated_ids = []
    for reference in reference_front:
        matches = [
            candidate["id"] for candidate in candidate_front
            if dominates(candidate, reference)
        ]
        if matches:
            dominated_ids.append(reference["id"])
        else:
            undominated_ids.append(reference["id"])
    return {
        "candidate_dominates_entire_reference_front": not undominated_ids,
        "reference_points_dominated": len(dominated_ids),
        "reference_front_size": len(reference_front),
        "undominated_reference_ids": undominated_ids,
    }


def run_family_search(
    schedules: dict[str, list[tuple[str, list[float]]]],
    parameters: Parameters,
    dt: float,
    include_fronts: bool = True,
) -> dict[str, Any]:
    evaluated = {
        family: evaluate_arm(items, parameters, dt)
        for family, items in schedules.items()
    }
    selected = {family: select_best(rows) for family, rows in evaluated.items()}
    result = {
        "selected": selected,
        "comparisons": {
            "pause_vs_no_pause": classify(
                selected["stepped_with_pause"], selected["stepped_no_pause"]
            ),
            "pause_vs_single_pulse": classify(
                selected["stepped_with_pause"], selected["single_pulse"]
            ),
            "no_pause_vs_single_pulse": classify(
                selected["stepped_no_pause"], selected["single_pulse"]
            ),
        },
    }
    if include_fronts:
        fronts = {family: pareto_front(rows) for family, rows in evaluated.items()}
        result["pareto_fronts"] = fronts
        result["front_relations"] = {
            "pause_vs_no_pause": front_relation(
                fronts["stepped_with_pause"], fronts["stepped_no_pause"]
            ),
            "no_pause_vs_pause": front_relation(
                fronts["stepped_no_pause"], fronts["stepped_with_pause"]
            ),
        }
    return result


def _validate_schedule_spaces(
    single: list[tuple[str, list[float]]],
    no_pause: list[tuple[str, list[float]]],
    with_pause: list[tuple[str, list[float]]],
) -> None:
    assert len(single) == 6 and len({x[0] for x in single}) == 6
    assert len(no_pause) == 608 and len({x[0] for x in no_pause}) == 608
    assert len(with_pause) == 613 and len({x[0] for x in with_pause}) == 613
    no_ids = {x[0] for x in no_pause}
    pause_ids = {x[0] for x in with_pause}
    assert no_ids.isdisjoint(pause_ids)
    assert len(no_ids | pause_ids) == 1221
    for _, sequence in single + no_pause + with_pause:
        assert len(sequence) == SLOT_COUNT
        assert math.isclose(
            sum(sequence) * SLOT_DURATION,
            ENERGY_BUDGET,
            rel_tol=0.0,
            abs_tol=1e-10,
        )
        assert min(sequence) >= 0.0 and max(sequence) <= MAX_POWER
    for _, sequence in no_pause:
        assert not _has_internal_zero(sequence)
    for _, sequence in with_pause:
        assert _has_internal_zero(sequence)


def run_sensitivity(
    schedules: dict[str, list[tuple[str, list[float]]]],
    latent_coefficient: float,
) -> dict[str, Any]:
    scenarios = []
    counts: dict[str, int] = {}
    for factors in itertools.product(SENSITIVITY_FACTORS, repeat=4):
        overrides = {
            field: getattr(BASE_PARAMETERS, field) * factor
            for field, factor in zip(SENSITIVITY_FIELDS, factors)
        }
        parameters = replace(
            BASE_PARAMETERS,
            latent_coefficient=latent_coefficient,
            **overrides,
        )
        result = run_family_search(schedules, parameters, BASE_PARAMETERS.dt, include_fronts=False)
        classification = result["comparisons"]["pause_vs_no_pause"]
        counts[classification] = counts.get(classification, 0) + 1
        scenarios.append({
            "factors": dict(zip(SENSITIVITY_FIELDS, factors)),
            "pause_vs_no_pause": classification,
            "selected": {
                family: {
                    "id": row["id"],
                    "metrics": row["metrics"],
                }
                for family, row in result["selected"].items()
            },
        })
    return {
        "scenario_count": len(scenarios),
        "classification_counts": counts,
        "scenarios": scenarios,
    }


def run_analysis() -> dict[str, Any]:
    single = build_single_pulse_schedules()
    no_pause, with_pause = build_stepped_schedules()
    _validate_schedule_spaces(single, no_pause, with_pause)
    schedules = {
        "single_pulse": single,
        "stepped_no_pause": no_pause,
        "stepped_with_pause": with_pause,
    }

    base = {}
    convergence_runs = {}
    sensitivity = {}
    convergence_checks = {}
    for latent in LATENT_LEVELS:
        params = replace(BASE_PARAMETERS, latent_coefficient=latent)
        base[str(latent)] = run_family_search(schedules, params, params.dt)

        runs = []
        for dt in (0.01, 0.005, 0.0025):
            run_params = replace(params, dt=dt)
            runs.append({
                "dt": dt,
                **run_family_search(schedules, run_params, dt),
            })
        convergence_runs[str(latent)] = runs
        stable_ids = all(
            run["selected"][family]["id"] == runs[0]["selected"][family]["id"]
            for run in runs
            for family in schedules
        )
        finest, previous = runs[-1], runs[-2]
        deltas = {}
        for family in schedules:
            for metric in ("terminal_order", "peak_temperature"):
                key = f"{family}.{metric}"
                deltas[key] = abs(
                    finest["selected"][family]["metrics"][metric]
                    - previous["selected"][family]["metrics"][metric]
                )
        convergence_checks[str(latent)] = {
            "selected_ids_stable": stable_ids,
            "finest_step_deltas": deltas,
            "converged": stable_ids and all(v <= 1e-3 for v in deltas.values()),
        }
        sensitivity[str(latent)] = run_sensitivity(schedules, latent)

    for result in base.values():
        for row in result["selected"].values():
            metrics = row["metrics"]
            assert abs(metrics["energy_balance_residual"]) <= RESIDUAL_TOLERANCE
            assert math.isclose(metrics["input_energy"], ENERGY_BUDGET, abs_tol=1e-10)
            assert math.isclose(metrics["elapsed_time"], HORIZON, abs_tol=1e-10)
            assert all(math.isfinite(v) for v in metrics.values())

    return {
        "experiment_id": "ACFI-001",
        "protocol_version": "0.3",
        "classification": "PREREGISTERED_SYNTHETIC_COMPUTATION",
        "physical_execution": False,
        "latent_conditions": list(LATENT_LEVELS),
        "resource_constraints": {
            "horizon": HORIZON,
            "energy_budget": ENERGY_BUDGET,
            "max_power": MAX_POWER,
            "slot_duration": SLOT_DURATION,
            "slot_count": SLOT_COUNT,
            "stepped_power_levels": list(POWER_LEVELS),
        },
        "schedule_space_counts": {
            "single_pulse": len(single),
            "stepped_no_pause": len(no_pause),
            "stepped_with_pause": len(with_pause),
            "stepped_union": len(no_pause) + len(with_pause),
        },
        "base_comparison_by_latent_condition": base,
        "convergence": {
            "runs": convergence_runs,
            "checks": convergence_checks,
        },
        "sensitivity_by_latent_condition": sensitivity,
        "limitations": [
            "Dimensionless illustrative parameters; latent coefficient 1.0 is not calibrated.",
            "The order parameter is phenomenological, not measured crystallinity.",
            "Search is exhaustive only over the declared finite schedule spaces.",
            "Results are conditional on the unchanged v0.1 surrogate equations.",
            "No physical material, device, energy-saving, or hardware claim.",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run_analysis(), indent=2, sort_keys=True))

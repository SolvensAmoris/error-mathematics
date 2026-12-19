#!/usr/bin/env python3
"""ACFI-001 phenomenological thermal/state-transition sandbox.

This is a dimensionless synthetic model, not a PCM material model.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
import json
from math import isfinite
from typing import Iterable


@dataclass(frozen=True)
class Parameters:
    ambient: float = 0.0
    heat_capacity: float = 10.0
    thermal_conductance: float = 0.5
    latent_coefficient: float = 1.0
    crystallization_low: float = 1.5
    melt_threshold: float = 5.0
    crystallization_rate: float = 0.8
    melt_rate: float = 1.0
    dt: float = 0.02


@dataclass(frozen=True)
class Segment:
    name: str
    duration: float
    power: float


def _validate(params: Parameters, schedule: Iterable[Segment]) -> list[Segment]:
    segments = list(schedule)
    if params.heat_capacity <= 0 or params.thermal_conductance < 0:
        raise ValueError("heat capacity must be positive and conductance nonnegative")
    if params.dt <= 0:
        raise ValueError("dt must be positive")
    if params.crystallization_rate < 0 or params.melt_rate < 0:
        raise ValueError("kinetic rates must be nonnegative")
    if params.crystallization_low >= params.melt_threshold:
        raise ValueError("crystallization window must lie below melt threshold")
    numeric_parameters = (
        params.ambient, params.heat_capacity, params.thermal_conductance,
        params.latent_coefficient, params.crystallization_low,
        params.melt_threshold, params.crystallization_rate,
        params.melt_rate, params.dt,
    )
    if not all(isfinite(value) for value in numeric_parameters):
        raise ValueError("all model parameters must be finite")
    for segment in segments:
        if (
            not segment.name or not isfinite(segment.duration)
            or not isfinite(segment.power) or segment.duration <= 0
            or segment.power < 0
        ):
            raise ValueError("segments need a name, finite positive duration, and finite nonnegative power")
    return segments


def simulate(
    schedule: Iterable[Segment],
    params: Parameters = Parameters(),
    initial_temperature: float = 0.0,
    initial_order: float = 0.0,
    include_step_ledger: bool = False,
) -> dict:
    """Run explicit Euler updates and return a complete synthetic ledger."""
    segments = _validate(params, schedule)
    if not isfinite(initial_temperature) or not isfinite(initial_order):
        raise ValueError("initial state must be finite")
    if not 0.0 <= initial_order <= 1.0:
        raise ValueError("initial_order must be in [0, 1]")

    temperature = float(initial_temperature)
    order = float(initial_order)
    initial_temperature_value = temperature
    initial_order_value = order
    input_energy = 0.0
    exported_heat = 0.0
    elapsed = 0.0
    peak_temperature = temperature
    events = []
    step_ledger = []

    for segment_index, segment in enumerate(segments):
        n_steps = max(1, round(segment.duration / params.dt))
        step = segment.duration / n_steps
        t_start, x_start = temperature, order
        preconditions = {
            "finite_temperature": isfinite(temperature),
            "order_in_unit_interval": 0.0 <= order <= 1.0,
            "segment_validated": True,
        }
        if not all(preconditions.values()):
            raise RuntimeError("phase precondition failed")

        for step_index in range(n_steps):
            time_before = elapsed
            temperature_before = temperature
            old_order = order
            if temperature >= params.melt_threshold:
                dx_rate = -params.melt_rate * order
            elif temperature >= params.crystallization_low:
                dx_rate = params.crystallization_rate * (1.0 - order)
            else:
                dx_rate = 0.0

            order = min(1.0, max(0.0, order + dx_rate * step))
            heat_flow_out = params.thermal_conductance * (
                temperature - params.ambient
            )
            input_energy += segment.power * step
            exported_increment = heat_flow_out * step
            exported_heat += exported_increment

            temperature += (step / params.heat_capacity) * (
                segment.power
                - heat_flow_out
                + params.latent_coefficient * (order - old_order) / step
            )
            elapsed += step
            peak_temperature = max(peak_temperature, temperature)
            if include_step_ledger:
                step_ledger.append({
                    "segment_index": segment_index,
                    "segment_name": segment.name,
                    "step_index": step_index,
                    "time_start": time_before,
                    "time_end": elapsed,
                    "power": segment.power,
                    "temperature_before": temperature_before,
                    "temperature_after": temperature,
                    "order_before": old_order,
                    "order_after": order,
                    "exported_heat_signed": exported_increment,
                    "peak_temperature_after": peak_temperature,
                })

        postconditions = {
            "finite_temperature": isfinite(temperature),
            "order_in_unit_interval": 0.0 <= order <= 1.0,
        }
        if not all(postconditions.values()):
            raise RuntimeError("phase postcondition failed")

        events.append({
            "phase": segment.name,
            "duration": segment.duration,
            "power": segment.power,
            "temperature_before": t_start,
            "temperature_after": temperature,
            "order_before": x_start,
            "order_after": order,
            "preconditions": preconditions,
            "postconditions": postconditions,
        })

    residual = (
        input_energy
        - exported_heat
        + params.latent_coefficient * (order - initial_order_value)
        - params.heat_capacity * (temperature - initial_temperature_value)
    )

    output = {
        "model": "ACFI-001 dimensionless phenomenological surrogate v0.1",
        "parameters": asdict(params),
        "initial_state": {
            "temperature": initial_temperature_value,
            "order": initial_order_value,
        },
        "final_state": {"temperature": temperature, "order": order},
        "ledger": {
            "input_energy": input_energy,
            "exported_heat_signed": exported_heat,
            "elapsed_time": elapsed,
            "peak_temperature": peak_temperature,
            "energy_balance_residual": residual,
        },
        "events": events,
        "physical_execution": False,
    }
    if include_step_ledger:
        output["step_ledger"] = step_ledger
    return output


def demo() -> dict:
    # Exploratory schedules: equal input energy, unequal elapsed time.
    reference = [
        Segment("single_pulse", 2.0, 20.0),
    ]
    phased = [
        Segment("heat", 0.8, 20.0),
        Segment("relax", 0.4, 0.0),
        Segment("anneal", 1.2, 20.0),
    ]
    return {
        "notice": "Illustrative schedules only; no material calibration or device claim.",
        "reference": simulate(reference),
        "phased": simulate(phased),
    }


if __name__ == "__main__":
    print(json.dumps(demo(), indent=2, sort_keys=True))

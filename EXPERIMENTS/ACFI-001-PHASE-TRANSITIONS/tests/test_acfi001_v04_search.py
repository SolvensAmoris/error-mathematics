import sys
import unittest
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).resolve()
SRC = HERE.parents[1] / "src"
sys.path.insert(0, str(SRC))

from acfi001_sim import Parameters, Segment, simulate
from acfi001_v04_search import (
    ENERGY_TOLERANCE,
    ENERGY_BUDGET,
    HORIZON,
    SLOT_DURATION,
    build_paired_schedules,
    move_zeros_to_lead,
    move_zeros_to_tail,
    validate_paired_schedules,
    evaluate_schedule,
    paired_metrics,
    MATERIAL_PEAK_DELTA,
)


class ACFI001V04Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pairs = build_paired_schedules()

    def test_exact_613_triplets_and_1226_pairs(self):
        self.assertEqual(len(self.pairs), 613)
        self.assertEqual(len({p["source_id"] for p in self.pairs}), 613)
        self.assertEqual(2 * len(self.pairs), 1226)
        validate_paired_schedules(self.pairs)

    def test_operators_preserve_active_order_and_power_multiset(self):
        for pair in self.pairs:
            source = pair["I"][1]
            for arm in ("T", "L"):
                transformed = pair[arm][1]
                self.assertEqual(sorted(source), sorted(transformed))
                self.assertEqual(
                    [v for v in source if v > 0],
                    [v for v in transformed if v > 0],
                )
                self.assertEqual(source.count(0.0), transformed.count(0.0))
                self.assertAlmostEqual(
                    sum(transformed) * SLOT_DURATION,
                    ENERGY_BUDGET,
                    delta=ENERGY_TOLERANCE,
                )
                self.assertAlmostEqual(
                    len(transformed) * SLOT_DURATION,
                    HORIZON,
                    delta=ENERGY_TOLERANCE,
                )

    def test_tail_and_lead_operators_are_deterministic(self):
        source = [0.0, 20.0, 10.0, 0.0, 20.0, 10.0, 0.0, 0.0, 20.0, 10.0, 0.0, 10.0]
        self.assertEqual(
            move_zeros_to_tail(source),
            [20.0, 10.0, 20.0, 10.0, 20.0, 10.0, 10.0, 0.0, 0.0, 0.0, 0.0, 0.0],
        )
        self.assertEqual(
            move_zeros_to_lead(source),
            [0.0, 0.0, 0.0, 0.0, 0.0, 20.0, 10.0, 20.0, 10.0, 20.0, 10.0, 10.0],
        )

    def test_per_step_ledger_is_opt_in_and_adds_no_model_change(self):
        schedule = [
            Segment("active", 0.2, 20.0),
            Segment("rest", 0.2, 0.0),
        ]
        params = Parameters(dt=0.01, latent_coefficient=0.0)
        plain = simulate(schedule, params=params)
        traced = simulate(schedule, params=params, include_step_ledger=True)
        self.assertNotIn("step_ledger", plain)
        self.assertIn("step_ledger", traced)
        self.assertEqual(plain["final_state"], traced["final_state"])
        self.assertEqual(plain["ledger"], traced["ledger"])
        self.assertEqual(len(traced["step_ledger"]), 40)

    def test_pair_materiality_threshold_and_order_constraint(self):
        internal = {"id": "I", "metrics": {"terminal_order": 0.8, "peak_temperature": 3.0}}
        control = {"id": "T", "metrics": {"terminal_order": 0.8, "peak_temperature": 3.0 + MATERIAL_PEAK_DELTA + 1e-4}}
        result = paired_metrics(internal, control)
        self.assertTrue(result["material_improvement"])
        control_low_order = {"id": "T-low", "metrics": {"terminal_order": 0.80000000001, "peak_temperature": 3.0 + MATERIAL_PEAK_DELTA}}
        self.assertFalse(paired_metrics(internal, control_low_order)["material_improvement"])


if __name__ == "__main__":
    unittest.main()

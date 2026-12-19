import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from acfi001_sim import Parameters, Segment, demo, simulate


class ACFI001ModelTests(unittest.TestCase):
    def test_energy_ledger_closes_within_floating_point_tolerance(self):
        result = simulate([
            Segment("heat", 0.8, 2.2),
            Segment("relax", 0.4, 0.0),
            Segment("anneal", 0.8, 2.2),
        ])
        self.assertLess(abs(result["ledger"]["energy_balance_residual"]), 1e-10)

    def test_order_parameter_remains_bounded(self):
        result = simulate([
            Segment("high_heat", 1.0, 20.0),
            Segment("cool", 1.0, 0.0),
            Segment("anneal", 2.0, 2.0),
        ])
        self.assertGreaterEqual(result["final_state"]["order"], 0.0)
        self.assertLessEqual(result["final_state"]["order"], 1.0)

    def test_rejects_invalid_schedule(self):
        with self.assertRaises(ValueError):
            simulate([Segment("invalid", 0.0, 1.0)])

    def test_phase_guards_are_recorded(self):
        result = simulate([Segment("heat", 0.8, 2.2)])
        event = result["events"][0]
        self.assertTrue(all(event["preconditions"].values()))
        self.assertTrue(all(event["postconditions"].values()))

    def test_exploratory_demo_uses_equal_input_energy(self):
        result = demo()
        reference = result["reference"]
        phased = result["phased"]
        self.assertAlmostEqual(
            reference["ledger"]["input_energy"],
            phased["ledger"]["input_energy"],
            places=10,
        )
        self.assertGreater(reference["final_state"]["order"], 0.60)
        self.assertGreater(phased["final_state"]["order"], 0.60)
        self.assertGreater(
            phased["ledger"]["elapsed_time"],
            reference["ledger"]["elapsed_time"],
        )
        self.assertLess(
            phased["ledger"]["peak_temperature"],
            reference["ledger"]["peak_temperature"],
        )

    def test_model_marks_output_as_synthetic(self):
        result = simulate([Segment("idle", 0.2, 0.0)])
        self.assertFalse(result["physical_execution"])


if __name__ == "__main__":
    unittest.main()

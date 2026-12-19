import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve()
SRC = HERE.parents[1] / "src"
sys.path.insert(0, str(SRC))

from acfi001_v02_search import (
    ENERGY_BUDGET,
    HORIZON,
    MAX_POWER,
    SLOT_DURATION,
    build_phased_schedules,
    build_single_pulse_schedules,
    evaluate_arm,
    select_lexicographic_best,
    classify_comparison,
    BASE_PARAMETERS,
)


class ACFI001V02Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.single = build_single_pulse_schedules()
        cls.phased = build_phased_schedules()

    def test_frozen_schedule_space_counts_and_uniqueness(self):
        self.assertEqual(len(self.single), 6)
        self.assertEqual(len({name for name, _ in self.single}), 6)
        self.assertEqual(len(self.phased), 613)
        self.assertEqual(len({name for name, _ in self.phased}), 613)

    def test_all_schedules_obey_equal_energy_horizon_and_power_cap(self):
        for _, sequence in self.single + self.phased:
            self.assertEqual(len(sequence), 12)
            self.assertAlmostEqual(
                sum(sequence) * SLOT_DURATION, ENERGY_BUDGET, places=10
            )
            self.assertLessEqual(max(sequence), MAX_POWER)
            self.assertGreaterEqual(min(sequence), 0.0)
            self.assertAlmostEqual(len(sequence) * SLOT_DURATION, HORIZON)

    def test_base_search_comparison_is_deterministic_and_energy_matched(self):
        single = select_lexicographic_best(
            evaluate_arm(self.single, BASE_PARAMETERS, BASE_PARAMETERS.dt)
        )
        phased = select_lexicographic_best(
            evaluate_arm(self.phased, BASE_PARAMETERS, BASE_PARAMETERS.dt)
        )
        self.assertEqual(
            classify_comparison(phased, single), "PHASED_DOMINATES"
        )
        self.assertAlmostEqual(
            single["metrics"]["input_energy"],
            phased["metrics"]["input_energy"],
            places=10,
        )
        self.assertAlmostEqual(
            single["metrics"]["elapsed_time"],
            phased["metrics"]["elapsed_time"],
            places=10,
        )
        self.assertAlmostEqual(
            single["metrics"]["terminal_order"],
            phased["metrics"]["terminal_order"],
            places=10,
        )
        self.assertLess(
            phased["metrics"]["peak_temperature"],
            single["metrics"]["peak_temperature"],
        )

    def test_selected_runs_close_declared_energy_ledger(self):
        for schedules in (self.single, self.phased):
            best = select_lexicographic_best(
                evaluate_arm(schedules, BASE_PARAMETERS, BASE_PARAMETERS.dt)
            )
            self.assertLess(
                abs(best["metrics"]["energy_balance_residual"]), 1e-10
            )


if __name__ == "__main__":
    unittest.main()

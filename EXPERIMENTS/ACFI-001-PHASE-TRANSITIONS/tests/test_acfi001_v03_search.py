import sys
import unittest
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).resolve()
SRC = HERE.parents[1] / "src"
sys.path.insert(0, str(SRC))

from acfi001_sim import Parameters
from acfi001_v02_search import build_single_pulse_schedules
from acfi001_v03_search import (
    ENERGY_BUDGET,
    HORIZON,
    SLOT_DURATION,
    build_stepped_schedules,
    evaluate_arm,
    select_best,
    classify,
    _validate_schedule_spaces,
)


class ACFI001V03Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.single = build_single_pulse_schedules()
        cls.no_pause, cls.with_pause = build_stepped_schedules()
        _validate_schedule_spaces(cls.single, cls.no_pause, cls.with_pause)

    def test_three_families_and_exact_partition(self):
        self.assertEqual(len(self.single), 6)
        self.assertEqual(len(self.no_pause), 608)
        self.assertEqual(len(self.with_pause), 613)
        self.assertEqual(
            len({sid for sid, _ in self.no_pause}
                | {sid for sid, _ in self.with_pause}),
            1221,
        )
        self.assertFalse(
            {sid for sid, _ in self.no_pause}
            & {sid for sid, _ in self.with_pause}
        )

    def test_all_schedules_have_equal_budget_and_horizon(self):
        for _, sequence in self.single + self.no_pause + self.with_pause:
            self.assertEqual(len(sequence), 12)
            self.assertAlmostEqual(
                sum(sequence) * SLOT_DURATION, ENERGY_BUDGET, places=10
            )
            self.assertAlmostEqual(len(sequence) * SLOT_DURATION, HORIZON)

    def test_latent_ablation_is_explicit_and_ledger_closes(self):
        for latent in (0.0, 1.0):
            params = replace(Parameters(dt=0.01), latent_coefficient=latent)
            for schedules in (self.single, self.no_pause, self.with_pause):
                best = select_best(evaluate_arm(schedules, params, params.dt))
                self.assertAlmostEqual(
                    best["metrics"]["input_energy"], ENERGY_BUDGET, places=10
                )
                self.assertAlmostEqual(
                    best["metrics"]["elapsed_time"], HORIZON, places=10
                )
                self.assertLess(
                    abs(best["metrics"]["energy_balance_residual"]), 1e-9
                )

    def test_classification_can_favor_either_family(self):
        pause = {"metrics": {"terminal_order": 0.8, "peak_temperature": 3.0}}
        no_pause = {"metrics": {"terminal_order": 0.8, "peak_temperature": 3.2}}
        self.assertEqual(classify(pause, no_pause), "PAUSE_DOMINATES")
        self.assertEqual(classify(no_pause, pause), "NO_PAUSE_DOMINATES")


if __name__ == "__main__":
    unittest.main()

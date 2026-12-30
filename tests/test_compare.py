"""Regression checks for the optional Content Ideas calculator."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/content-ideas/scripts/compare.py"


def calculate(*args):
    return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)],
                          capture_output=True, text=True)


class ComparisonTests(unittest.TestCase):
    def result(self, *args):
        proc = calculate(*args)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return json.loads(proc.stdout)

    def test_same_exposure_different_accounts(self):
        small = self.result(8400, 1800, 2100, 1900, 2000, 2200, 2000)
        large = self.result(120000, 140000, 90000, 115000, 125000, 110000)
        self.assertEqual(small["multiple"], 4.2)
        self.assertTrue(small["qualifies"])
        self.assertFalse(large["qualifies"])

    def test_unknown_is_distinct_from_below_threshold(self):
        for history in ([], [1, 2, 3, 4], [0, 0, 0, 1, 2]):
            with self.subTest(history=history):
                result = self.result(100, *history)
                self.assertIsNone(result["qualifies"])
                self.assertIsNone(result["multiple"])
                self.assertTrue(result["reason"])

    def test_threshold_and_even_median(self):
        history = [1, 2, 3, 4, 5, 6]
        self.assertTrue(self.result(7, *history)["qualifies"])
        self.assertFalse(self.result(7, *history, "--threshold", 2.1)["qualifies"])

    def test_use_latest_twelve(self):
        result = self.result(200, *([100] * 12 + [800] * 15))
        self.assertEqual((result["n"], result["median"]), (12, 100))

    def test_reject_invalid_data(self):
        for args in [(-1,), (2, -1), (20, "--threshold", "nan"), (20, "--threshold", 1)]:
            with self.subTest(args=args):
                self.assertNotEqual(calculate(*args).returncode, 0)


if __name__ == "__main__":
    unittest.main()

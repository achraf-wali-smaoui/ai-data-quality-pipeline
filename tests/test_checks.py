import unittest
from datetime import datetime, timedelta, timezone

from data_quality import assess


class QualityTests(unittest.TestCase):
    def setUp(self):
        self.start = datetime(2024, 1, 1, tzinfo=timezone.utc)
        self.hour = timedelta(hours=1)

    def test_detects_gap_without_filling(self):
        rows = [(self.start, 1), (self.start + 3 * self.hour, 2)]
        self.assertEqual(assess(rows, self.hour), [(rows[0][0], rows[1][0], 2)])

    def test_duplicate_rejected(self):
        with self.assertRaises(ValueError):
            assess([(self.start, 1), (self.start, 2)], self.hour)

    def test_invalid_values_and_naive_clock(self):
        with self.assertRaises(ValueError):
            assess([(self.start, float("nan"))], self.hour)
        with self.assertRaises(ValueError):
            assess([(datetime(2024, 1, 1), 1)], self.hour)

    def test_contiguous_records_have_no_gaps(self):
        rows = [(self.start, 1), (self.start + self.hour, 2)]
        self.assertEqual(assess(rows, self.hour), [])

    def test_boolean_is_not_a_measurement(self):
        with self.assertRaises(ValueError):
            assess([(self.start, True)], self.hour)

    def test_rejects_invalid_cadence_and_off_grid(self):
        with self.assertRaisesRegex(ValueError, "positive timedelta"):
            assess([], 1)
        with self.assertRaises(ValueError):
            assess([], timedelta(0))
        with self.assertRaises(ValueError):
            assess([(self.start, 1), (self.start + timedelta(minutes=90), 2)], self.hour)

    def test_integer_measurement_does_not_require_float_conversion(self):
        self.assertEqual(assess([(self.start, 10**400)], self.hour), [])


if __name__ == "__main__":
    unittest.main()

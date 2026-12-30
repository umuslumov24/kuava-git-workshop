import unittest

from telemetry import to_ms


class TimestampTests(unittest.TestCase):
    def test_whole_seconds(self):
        self.assertEqual(to_ms(2), 2000)

    def test_fractional_seconds(self):
        self.assertEqual(to_ms(1.5), 1500)

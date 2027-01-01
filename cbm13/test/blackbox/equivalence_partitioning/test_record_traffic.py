"""Black-box testing, equivalence partitioning.

Function: traffic_app.traffic.record_traffic
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Road: existing / unknown / empty.
    Level: valid / invalid.
    Time: valid / not ISO / not text / with time zone.
"""

import unittest

from testing_helpers import sample
from traffic_app.traffic import record_traffic


class RecordTrafficEquivalencePartitioningTest(unittest.TestCase):

    def test_valid(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Class: valid, all valid
        data = sample()
        # Expected: {"road_id": "R2", "level": "high", "updated_at":
        #   "2026-12-31T10:00:00"}
        # Actual: {"road_id": "R2", "level": "high", "updated_at":
        #   "2026-12-31T10:00:00"}
        result = record_traffic(data, "R2", "High", "2026-12-31T10:00:00")
        self.assertEqual(
            result,
            {
                "road_id": "R2",
                "level": "high",
                "updated_at": "2026-12-31T10:00:00",
            },
        )
        self.assertEqual(data["traffic"][-1], result)

    def test_first_record(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Class: valid, road has no record yet
        data = sample(traffic=[])
        # Expected: result["level"] is "low"
        # Actual: result["level"] is "low"
        result = record_traffic(data, "R7", "low", "2026-12-31T10:00:00")
        self.assertEqual(result["level"], "low")
        self.assertEqual(len(data["traffic"]), 1)

    def test_unknown_road(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Class: invalid, road unknown
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            record_traffic(data, "R9", "low", "2026-12-31T10:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_empty_road(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Class: invalid, road ID empty
        data = sample()
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Road ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            record_traffic(data, "", "low", "2026-12-31T10:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_invalid_level(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Class: invalid, level invalid
        data = sample()
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Traffic level must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            record_traffic(data, "R2", "busy", "2026-12-31T10:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_time_not_iso(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Class: invalid, time not ISO
        data = sample()
        # Expected: ValueError containing "Time must be ISO"
        # Actual: ValueError: Time must be ISO text such as
        #   2026-12-31T09:00:00.
        with self.assertRaisesRegex(ValueError, "Time must be ISO"):
            record_traffic(data, "R2", "low", "10 o'clock")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_time_not_text(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Class: invalid, time not text
        data = sample()
        # Expected: ValueError containing "Time must be ISO"
        # Actual: ValueError: Time must be ISO text such as
        #   2026-12-31T09:00:00.
        with self.assertRaisesRegex(ValueError, "Time must be ISO"):
            record_traffic(data, "R2", "low", None)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_time_zone(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Class: invalid, time has a time zone
        data = sample()
        # Expected: ValueError containing "time zone"
        # Actual: ValueError: Time must not include a time zone.
        with self.assertRaisesRegex(ValueError, "time zone"):
            record_traffic(data, "R2", "low", "2026-12-31T10:00:00+01:00")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()

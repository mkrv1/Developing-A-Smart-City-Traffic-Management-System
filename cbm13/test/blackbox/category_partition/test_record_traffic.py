"""Black-box testing, category partition.

Function: traffic_app.traffic.record_traffic
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/record_traffic. TSLgenerator turned it into the 8
test frames in tsl/record_traffic.tsl. Each test below is one of those frames
with real values.
"""

import unittest

from testing_helpers import sample
from traffic_app.traffic import record_traffic


class RecordTrafficCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_unknown(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Test frame: 1 <error> Road = unknown
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            record_traffic(data, "R9", "low", "2026-12-31T10:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_blank(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Test frame: 2 <error> Road = blank
        data = sample()
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Road ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            record_traffic(data, "", "low", "2026-12-31T10:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_3_invalid(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Test frame: 3 <error> Level = invalid
        data = sample()
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Traffic level must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            record_traffic(data, "R2", "busy", "2026-12-31T10:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_4_not_iso(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Test frame: 4 <error> Time = not ISO
        data = sample()
        # Expected: ValueError containing "Time must be ISO"
        # Actual: ValueError: Time must be ISO text such as
        #   2026-12-31T09:00:00.
        with self.assertRaisesRegex(ValueError, "Time must be ISO"):
            record_traffic(data, "R2", "low", "10 o'clock")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_5_not_text(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Test frame: 5 <error> Time = not text
        data = sample()
        # Expected: ValueError containing "Time must be ISO"
        # Actual: ValueError: Time must be ISO text such as
        #   2026-12-31T09:00:00.
        with self.assertRaisesRegex(ValueError, "Time must be ISO"):
            record_traffic(data, "R2", "low", None)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_6_with_time_zone(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Test frame: 6 <error> Time = with time zone
        data = sample()
        # Expected: ValueError containing "time zone"
        # Actual: ValueError: Time must not include a time zone.
        with self.assertRaisesRegex(ValueError, "time zone"):
            record_traffic(data, "R2", "low", "2026-12-31T10:00:00+01:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_7_existing_none_valid_iso_text(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Test frame: 7 Road = existing, Earlier records = none, Level = valid,
        #   Time = ISO text
        data = sample(traffic=[])
        # Expected: result["level"] is "low"
        # Actual: result["level"] is "low"
        result = record_traffic(data, "R7", "low", "2026-12-31T10:00:00")
        self.assertEqual(result["level"], "low")
        self.assertEqual(len(data["traffic"]), 1)

    def test_frame_8_existing_some_valid_iso_text(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Test frame: 8 Road = existing, Earlier records = some, Level = valid,
        #   Time = ISO text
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


if __name__ == "__main__":
    unittest.main()

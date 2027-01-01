"""Black-box testing, category partition.

Function: traffic_app.traffic.update_traffic
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/update_traffic. TSLgenerator turned it into the 7
test frames in tsl/update_traffic.tsl. Each test below is one of those frames
with real values.
"""

import unittest

from testing_helpers import sample
from traffic_app.traffic import update_traffic


class UpdateTrafficCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_without_a_record(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Test frame: 1 <error> Road = without a record
        data = sample()
        # Expected: ValueError containing "Use record_traffic first"
        # Actual: ValueError: Road R6 has no traffic record. Use record_traffic
        #   first.
        with self.assertRaisesRegex(ValueError, "Use record_traffic first"):
            update_traffic(data, "R6", "low", "2026-12-31T10:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_unknown(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Test frame: 2 <error> Road = unknown
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            update_traffic(data, "R9", "low", "2026-12-31T10:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_3_invalid_level(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Test frame: 3 <error> Level = invalid level
        data = sample()
        # Expected: ValueError containing "level is required"
        # Actual: ValueError: Traffic level is required.
        with self.assertRaisesRegex(ValueError, "level is required"):
            update_traffic(data, "R1", None, "2026-12-31T10:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_4_older(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Test frame: 4 <error> Time = older
        data = sample()
        # Expected: ValueError containing "older than the latest"
        # Actual: ValueError: The new time is older than the latest record.
        with self.assertRaisesRegex(ValueError, "older than the latest"):
            update_traffic(data, "R1", "high", "2026-12-31T09:29:59")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_5_not_iso(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Test frame: 5 <error> Time = not ISO
        data = sample()
        # Expected: ValueError containing "Time must be ISO"
        # Actual: ValueError: Time must be ISO text such as
        #   2026-12-31T09:00:00.
        with self.assertRaisesRegex(ValueError, "Time must be ISO"):
            update_traffic(data, "R1", "low", "later")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_6_with_a_record_valid_newer(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Test frame: 6 Road = with a record, Level = valid, Time = newer
        data = sample()
        # Expected: result["level"] is "low"
        # Actual: result["level"] is "low"
        result = update_traffic(data, "R1", "low", "2026-12-31T10:00:00")
        self.assertEqual(result["level"], "low")
        self.assertEqual(len(data["traffic"]), 6)
        self.assertEqual(data["traffic"][1], result)

    def test_frame_7_with_a_record_valid_same_as_latest(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Test frame: 7 Road = with a record, Level = valid, Time = same as
        #   latest
        data = sample()
        # Expected: result["level"] is "high"
        # Actual: result["level"] is "high"
        result = update_traffic(data, "R1", "high", "2026-12-31T09:30:00")
        self.assertEqual(result["level"], "high")


if __name__ == "__main__":
    unittest.main()

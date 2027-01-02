"""Black-box testing, category partition.

Function: traffic_app.traffic.flag_outdated_traffic
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/flag_outdated_traffic. TSLgenerator turned it
into the 7 test frames in tsl/flag_outdated_traffic.tsl. Each test below is one
of those frames with real values.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.traffic import flag_outdated_traffic


class FlagOutdatedTrafficCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_not_iso(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Test frame: 1 <error> Now = not ISO
        data = sample()
        # Expected: ValueError containing "Time must be ISO"
        # Actual: ValueError: Time must be ISO text such as
        #   2026-12-31T09:00:00.
        with self.assertRaisesRegex(ValueError, "Time must be ISO"):
            flag_outdated_traffic(data, "now", 60)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_zero(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Test frame: 2 <error> Maximum age = zero
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Maximum age must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            flag_outdated_traffic(data, "2026-12-31T10:00:00", 0)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_3_negative(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Test frame: 3 <error> Maximum age = negative
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Maximum age must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            flag_outdated_traffic(data, "2026-12-31T10:00:00", -5)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_4_not_a_number(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Test frame: 4 <error> Maximum age = not a number
        data = sample()
        # Expected: ValueError containing "must be a number"
        # Actual: ValueError: Maximum age must be a number.
        with self.assertRaisesRegex(ValueError, "must be a number"):
            flag_outdated_traffic(data, "2026-12-31T10:00:00", "60")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_5_iso_text_valid_recent(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Test frame: 5 Now = ISO text, Maximum age = valid, Latest record =
        #   recent
        data = sample(roads=[road("R1")])
        # Expected: []
        # Actual: []
        result = flag_outdated_traffic(data, "2026-12-31T10:00:00", 30)
        self.assertEqual(result, [])

    def test_frame_6_iso_text_valid_outdated(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Test frame: 6 Now = ISO text, Maximum age = valid, Latest record =
        #   outdated
        data = sample()
        # Expected: ["R3", "R5"]
        # Actual: ["R3", "R5"]
        result = flag_outdated_traffic(data, "2026-12-31T10:00:00", 60)
        self.assertEqual(result, ["R3", "R5"])

    def test_frame_7_iso_text_valid_no_record(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Test frame: 7 Now = ISO text, Maximum age = valid, Latest record = no
        #   record
        data = sample(roads=[road("R7")])
        # Expected: []
        # Actual: []
        result = flag_outdated_traffic(data, "2027-12-31T10:00:00", 1)
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()

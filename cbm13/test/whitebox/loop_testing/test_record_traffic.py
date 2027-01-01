"""White-box testing, loop testing.

Function: traffic_app.traffic.record_traffic
Tool: unittest, coverage.py

Loop under test: inside find_road: the search for the road in the n = 7 roads.
"""

import unittest

from testing_helpers import sample
from traffic_app.traffic import record_traffic


class RecordTrafficLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Passes through the loop: 0
        data = sample(roads=[])
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R1 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            record_traffic(data, "R1", "low", "2026-12-31T10:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample(roads=[]))

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Passes through the loop: 1
        data = sample()
        # Expected: result["road_id"] is "R1"
        # Actual: result["road_id"] is "R1"
        result = record_traffic(data, "R1", "low", "2026-12-31T10:00:00")
        self.assertEqual(result["road_id"], "R1")

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Passes through the loop: 2
        data = sample()
        # Expected: result["road_id"] is "R2"
        # Actual: result["road_id"] is "R2"
        result = record_traffic(data, "R2", "low", "2026-12-31T10:00:00")
        self.assertEqual(result["road_id"], "R2")

    def test_passes_all_but_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Passes through the loop: n - 1 = 6
        data = sample()
        # Expected: result["road_id"] is "R6"
        # Actual: result["road_id"] is "R6"
        result = record_traffic(data, "R6", "low", "2026-12-31T10:00:00")
        self.assertEqual(result["road_id"], "R6")

    def test_passes_all(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Passes through the loop: n = 7
        data = sample()
        # Expected: result["road_id"] is "R7"
        # Actual: result["road_id"] is "R7"
        result = record_traffic(data, "R7", "low", "2026-12-31T10:00:00")
        self.assertEqual(result["road_id"], "R7")

    def test_passes_all_no_match(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Passes through the loop: n = 7, not found
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            record_traffic(data, "R8", "low", "2026-12-31T10:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()

"""White-box testing, loop testing.

Function: traffic_app.traffic.update_traffic
Tool: unittest, coverage.py

Loop under test: inside get_road_traffic: the search for the latest of n
records.
"""

import unittest

from testing_helpers import record, sample
from traffic_app.traffic import update_traffic


class UpdateTrafficLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Passes through the loop: 0
        data = sample(traffic=[])
        # Expected: ValueError containing "Use record_traffic first"
        # Actual: ValueError: Road R1 has no traffic record. Use record_traffic
        #   first.
        with self.assertRaisesRegex(ValueError, "Use record_traffic first"):
            update_traffic(data, "R1", "low", "2026-12-31T10:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample(traffic=[]))

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Passes through the loop: 1
        data = sample(traffic=[record("R1", "high")])
        # Expected: result["level"] is "low"
        # Actual: result["level"] is "low"
        result = update_traffic(data, "R1", "low", "2026-12-31T10:00:00")
        self.assertEqual(result["level"], "low")

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Passes through the loop: 2, only the latest is changed
        data = sample(
            traffic=[record("R1", "high"), record("R1", "high", "09:30")]
        )
        # Expected: [item["level"] for item in data["traffic"]] is ["high",
        #   "low"]
        # Actual: [item["level"] for item in data["traffic"]] is ["high",
        #   "low"]
        update_traffic(data, "R1", "low", "2026-12-31T10:00:00")
        self.assertEqual(
            [item["level"] for item in data["traffic"]], ["high", "low"]
        )

    def test_passes_many(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Passes through the loop: n = 6
        data = sample()
        # Expected: data["traffic"][5]["level"] is "high"
        # Actual: data["traffic"][5]["level"] is "high"
        update_traffic(data, "R5", "high", "2026-12-31T10:00:00")
        self.assertEqual(data["traffic"][5]["level"], "high")


if __name__ == "__main__":
    unittest.main()

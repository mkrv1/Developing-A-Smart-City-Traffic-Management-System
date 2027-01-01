"""White-box testing, branch testing.

Function: traffic_app.traffic.congestion_summary
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] there is a road 1
    [2] road 1 has no record
    [3] there are roads 2 and 3 (with no records)
    [4] there are no roads
    [5] at least half of all roads are high
    [6] any road is high

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F, 5T, 5F, 6T, 6F.
"""

import unittest

from testing_helpers import record, road, sample
from traffic_app.traffic import congestion_summary


class CongestionSummaryBranchTest(unittest.TestCase):

    def test_no_data(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # New branches: 1T, 2T, 3F, 4F, 5F, 6F
        data = sample(roads=[road("R1")], traffic=[])
        # Expected: result["no_data"] is 1
        # Actual: result["no_data"] is 1
        result = congestion_summary(data)
        self.assertEqual(result["no_data"], 1)
        self.assertEqual(result["status"], "light")

    def test_one_high_of_three(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # New branches: 2F, 3T, 6T
        data = sample(
            roads=[road("R1"), road("R2"), road("R3")],
            traffic=[record("R1", "high")],
        )
        # Expected: result["status"] is "moderate"
        # Actual: result["status"] is "moderate"
        result = congestion_summary(data)
        self.assertEqual(result["status"], "moderate")

    def test_no_roads(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # New branches: 1F, 4T
        data = sample(roads=[])
        # Expected: result["status"] is "no roads"
        # Actual: result["status"] is "no roads"
        result = congestion_summary(data)
        self.assertEqual(result["status"], "no roads")

    def test_one_high(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # New branches: 5T
        data = sample(roads=[road("R1")], traffic=[record("R1", "high")])
        # Expected: result["status"] is "heavy"
        # Actual: result["status"] is "heavy"
        result = congestion_summary(data)
        self.assertEqual(result["status"], "heavy")


if __name__ == "__main__":
    unittest.main()

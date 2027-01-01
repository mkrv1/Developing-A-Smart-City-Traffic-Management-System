"""White-box testing, condition testing.

Function: traffic_app.traffic.congestion_summary
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] latest is None
    a=T: test_one_high_of_three
    a=F: test_one_high_of_three

Condition 2:
    [a] roads
    a=T: test_one_high_of_three
    a=F: test_no_roads

Condition 3:
    [a] summary["high"] * 2 >= len(roads)
    a=T: test_one_high
    a=F: test_one_high_of_three

Condition 4:
    [a] summary["high"] > 0
    a=T: test_one_high_of_three
    a=F: test_no_data
"""

import unittest

from testing_helpers import record, road, sample
from traffic_app.traffic import congestion_summary


class CongestionSummaryConditionTest(unittest.TestCase):

    def test_one_high_of_three(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Conditions: 1: a=F; 1: a=T; 2: a=T; 3: a=F; 4: a=T
        data = sample(
            roads=[road("R1"), road("R2"), road("R3")],
            traffic=[record("R1", "high")],
        )
        # Expected: result["status"] is "moderate"
        # Actual: result["status"] is "moderate"
        result = congestion_summary(data)
        self.assertEqual(result["status"], "moderate")

    def test_no_roads(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Conditions: 2: a=F
        data = sample(roads=[])
        # Expected: result["status"] is "no roads"
        # Actual: result["status"] is "no roads"
        result = congestion_summary(data)
        self.assertEqual(result["status"], "no roads")

    def test_no_data(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Conditions: 4: a=F
        data = sample(roads=[road("R1")], traffic=[])
        # Expected: result["no_data"] is 1
        # Actual: result["no_data"] is 1
        result = congestion_summary(data)
        self.assertEqual(result["no_data"], 1)
        self.assertEqual(result["status"], "light")

    def test_one_high(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Conditions: 3: a=T
        data = sample(roads=[road("R1")], traffic=[record("R1", "high")])
        # Expected: result["status"] is "heavy"
        # Actual: result["status"] is "heavy"
        result = congestion_summary(data)
        self.assertEqual(result["status"], "heavy")


if __name__ == "__main__":
    unittest.main()

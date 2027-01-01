"""White-box testing, statement testing.

Function: traffic_app.traffic.congestion_summary
Tool: unittest, coverage.py

The function has 15 statements. Together the tests below execute all of them:
15 / 15 = 100% statement coverage.
"""

import unittest

from testing_helpers import record, road, sample
from traffic_app.traffic import congestion_summary


class CongestionSummaryStatementTest(unittest.TestCase):

    def test_one_high_of_three(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Statements: 12 new, 12 of 15 covered so far (80%)
        data = sample(
            roads=[road("R1"), road("R2"), road("R3")],
            traffic=[record("R1", "high")],
        )
        # Expected: result["status"] is "moderate"
        # Actual: result["status"] is "moderate"
        result = congestion_summary(data)
        self.assertEqual(result["status"], "moderate")

    def test_no_roads(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Statements: 1 new, 13 of 15 covered so far (86%)
        data = sample(roads=[])
        # Expected: result["status"] is "no roads"
        # Actual: result["status"] is "no roads"
        result = congestion_summary(data)
        self.assertEqual(result["status"], "no roads")

    def test_no_data(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Statements: 1 new, 14 of 15 covered so far (93%)
        data = sample(roads=[road("R1")], traffic=[])
        # Expected: result["no_data"] is 1
        # Actual: result["no_data"] is 1
        result = congestion_summary(data)
        self.assertEqual(result["no_data"], 1)
        self.assertEqual(result["status"], "light")

    def test_one_high(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Statements: 1 new, 15 of 15 covered so far (100%)
        data = sample(roads=[road("R1")], traffic=[record("R1", "high")])
        # Expected: result["status"] is "heavy"
        # Actual: result["status"] is "heavy"
        result = congestion_summary(data)
        self.assertEqual(result["status"], "heavy")


if __name__ == "__main__":
    unittest.main()

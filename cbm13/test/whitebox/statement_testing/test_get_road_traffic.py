"""White-box testing, statement testing.

Function: traffic_app.traffic.get_road_traffic
Tool: unittest, coverage.py

The function and its helpers (_require_road) have 13 statements. Together the
tests below execute all of them: 13 / 13 = 100% statement coverage.
"""

import unittest

from testing_helpers import record, sample
from traffic_app.traffic import get_road_traffic


class GetRoadTrafficStatementTest(unittest.TestCase):

    def test_second_other_road(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Statements: 12 new, 12 of 13 covered so far (92%)
        data = sample(traffic=[record("R1", "high"), record("R2")])
        # Expected: result["level"] is "high"
        # Actual: result["level"] is "high"
        result = get_road_traffic(data, "R1")
        self.assertEqual(result["level"], "high")

    def test_no_road(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Statements: 1 new, 13 of 13 covered so far (100%)
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            get_road_traffic(data, "R8")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()

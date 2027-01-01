"""White-box testing, statement testing.

Function: traffic_app.traffic.find_roads_without_traffic
Tool: unittest, coverage.py

The function has 5 statements. Together the tests below execute all of them: 5
/ 5 = 100% statement coverage.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.traffic import find_roads_without_traffic


class FindRoadsWithoutTrafficStatementTest(unittest.TestCase):

    def test_without_record(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Statements: 5 new, 5 of 5 covered so far (100%)
        data = sample(roads=[road("R1")], traffic=[])
        # Expected: ["R1"]
        # Actual: ["R1"]
        result = find_roads_without_traffic(data)
        self.assertEqual(result, ["R1"])


if __name__ == "__main__":
    unittest.main()

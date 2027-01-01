"""White-box testing, statement testing.

Function: traffic_app.roads.list_roads
Tool: unittest, coverage.py

The function has 1 statements. Together the tests below execute all of them: 1
/ 1 = 100% statement coverage.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import list_roads


class ListRoadsStatementTest(unittest.TestCase):

    def test_only_path(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.list_roads
        # Statements: 1 new, 1 of 1 covered so far (100%)
        data = sample(roads=[road("R2"), road("R1")])
        # Expected: IDs ["R1", "R2"]
        # Actual: IDs ["R1", "R2"]
        result = list_roads(data)
        self.assertEqual([item["id"] for item in result], ["R1", "R2"])


if __name__ == "__main__":
    unittest.main()

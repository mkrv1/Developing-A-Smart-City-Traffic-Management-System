"""White-box testing, branch testing.

Function: traffic_app.roads.list_roads
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    none

Branches to cover: none, the code is a straight line.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import list_roads


class ListRoadsBranchTest(unittest.TestCase):

    def test_only_path(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.list_roads
        # New branches: none (straight-line code)
        data = sample(roads=[road("R2"), road("R1")])
        # Expected: IDs ["R1", "R2"]
        # Actual: IDs ["R1", "R2"]
        result = list_roads(data)
        self.assertEqual([item["id"] for item in result], ["R1", "R2"])


if __name__ == "__main__":
    unittest.main()

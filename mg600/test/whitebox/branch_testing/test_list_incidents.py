"""White-box testing, branch testing.

Function: traffic_app.incidents.list_incidents
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    none

Branches to cover: none, the code is a straight line.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import list_incidents


class ListIncidentsBranchTest(unittest.TestCase):

    def test_only_path(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_incidents
        # New branches: none (straight-line code)
        data = sample(incidents=[incident("N2"), incident("N1")])
        # Expected: IDs ["N1", "N2"]
        # Actual: IDs ["N1", "N2"]
        result = list_incidents(data)
        self.assertEqual([item["id"] for item in result], ["N1", "N2"])


if __name__ == "__main__":
    unittest.main()

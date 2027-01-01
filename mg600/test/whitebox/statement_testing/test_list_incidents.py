"""White-box testing, statement testing.

Function: traffic_app.incidents.list_incidents
Tool: unittest, coverage.py

The function has 1 statements. Together the tests below execute all of them: 1
/ 1 = 100% statement coverage.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import list_incidents


class ListIncidentsStatementTest(unittest.TestCase):

    def test_only_path(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_incidents
        # Statements: 1 new, 1 of 1 covered so far (100%)
        data = sample(incidents=[incident("N2"), incident("N1")])
        # Expected: IDs ["N1", "N2"]
        # Actual: IDs ["N1", "N2"]
        result = list_incidents(data)
        self.assertEqual([item["id"] for item in result], ["N1", "N2"])


if __name__ == "__main__":
    unittest.main()

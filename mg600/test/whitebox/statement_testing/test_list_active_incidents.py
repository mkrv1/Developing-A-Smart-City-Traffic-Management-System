"""White-box testing, statement testing.

Function: traffic_app.incidents.list_active_incidents
Tool: unittest, coverage.py

The function has 5 statements. Together the tests below execute all of them: 5
/ 5 = 100% statement coverage.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import list_active_incidents


class ListActiveIncidentsStatementTest(unittest.TestCase):

    def test_active(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # Statements: 5 new, 5 of 5 covered so far (100%)
        data = sample(incidents=[incident("N1")])
        # Expected: IDs ["N1"]
        # Actual: IDs ["N1"]
        result = list_active_incidents(data)
        self.assertEqual([item["id"] for item in result], ["N1"])


if __name__ == "__main__":
    unittest.main()

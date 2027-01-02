"""White-box testing, statement testing.

Function: traffic_app.incidents.filter_incidents
Tool: unittest, coverage.py

The function has 10 statements. Together the tests below execute all of them:
10 / 10 = 100% statement coverage.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import filter_incidents


class FilterIncidentsStatementTest(unittest.TestCase):

    def test_by_road(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Statements: 8 new, 8 of 10 covered so far (80%)
        data = sample()
        # Expected: IDs ["N1"]
        # Actual: IDs ["N1"]
        result = filter_incidents(data, "R1")
        self.assertEqual([item["id"] for item in result], ["N1"])

    def test_bad_severity(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Statements: 1 new, 9 of 10 covered so far (90%)
        data = sample()
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Severity must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            filter_incidents(data, severity="")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_other_severity(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Statements: 1 new, 10 of 10 covered so far (100%)
        data = sample(incidents=[incident("N1", "R1", "low")])
        # Expected: []
        # Actual: []
        result = filter_incidents(data, "R1", "high")
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()

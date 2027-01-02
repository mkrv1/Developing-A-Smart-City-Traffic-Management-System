"""White-box testing, condition testing.

Function: traffic_app.incidents.filter_incidents
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] severity is not None
    [b] severity not in SEVERITIES
    a=T b=T: test_bad_severity
    a=T b=F: test_by_severity
    a=F b=T: test_by_road
    a=F b=F: impossible, severity is None, and None is never in SEVERITIES

Condition 2:
    [a] road_id is not None
    [b] incident["road_id"] != road_id
    a=T b=T: test_by_road
    a=T b=F: test_by_road
    a=F b=T: test_by_severity
    a=F b=F: impossible, road_id is None, and no incident has the road None

Condition 3:
    [a] severity is not None
    [b] incident["severity"] != severity
    a=T b=T: test_by_severity
    a=T b=F: test_by_severity
    a=F b=T: test_by_road
    a=F b=F: impossible, severity is None, and no incident has the severity
        None
"""

import unittest

from testing_helpers import sample
from traffic_app.incidents import filter_incidents


class FilterIncidentsConditionTest(unittest.TestCase):

    def test_by_road(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Conditions: 1: a=F b=T; 2: a=T b=F; 2: a=T b=T; 3: a=F b=T
        data = sample()
        # Expected: IDs ["N1"]
        # Actual: IDs ["N1"]
        result = filter_incidents(data, "R1")
        self.assertEqual([item["id"] for item in result], ["N1"])

    def test_by_severity(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Conditions: 1: a=T b=F; 2: a=F b=T; 3: a=T b=F; 3: a=T b=T
        data = sample()
        # Expected: IDs ["N3", "N4"]
        # Actual: IDs ["N3", "N4"]
        result = filter_incidents(data, severity="low")
        self.assertEqual([item["id"] for item in result], ["N3", "N4"])

    def test_bad_severity(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Conditions: 1: a=T b=T
        data = sample()
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Severity must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            filter_incidents(data, severity="")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()

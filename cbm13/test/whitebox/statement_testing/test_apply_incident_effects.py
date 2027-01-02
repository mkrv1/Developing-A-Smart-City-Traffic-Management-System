"""White-box testing, statement testing.

Function: traffic_app.traffic.apply_incident_effects
Tool: unittest, coverage.py

The function has 10 statements. Together the tests below execute all of them:
10 / 10 = 100% statement coverage.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.traffic import apply_incident_effects


class ApplyIncidentEffectsStatementTest(unittest.TestCase):

    def test_counted(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Statements: 9 new, 9 of 10 covered so far (90%)
        data = sample(incidents=[incident("N1", "R3")])
        # Expected: {"road_id": "R3", "base": 2, "extra": 1, "score": 3}
        # Actual: {"road_id": "R3", "base": 2, "extra": 1, "score": 3}
        result = apply_incident_effects(data, "R3")
        self.assertEqual(
            result, {"road_id": "R3", "base": 2, "extra": 1, "score": 3}
        )

    def test_no_data(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Statements: 1 new, 10 of 10 covered so far (100%)
        data = sample(traffic=[], incidents=[])
        # Expected: {"road_id": "R1", "base": 0, "extra": 0, "score": 0}
        # Actual: {"road_id": "R1", "base": 0, "extra": 0, "score": 0}
        result = apply_incident_effects(data, "R1")
        self.assertEqual(
            result, {"road_id": "R1", "base": 0, "extra": 0, "score": 0}
        )


if __name__ == "__main__":
    unittest.main()

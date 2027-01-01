"""White-box testing, branch testing.

Function: traffic_app.traffic.apply_incident_effects
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] the road does not exist
    [2] the road has no record
    [3] there is an incident
    [4] the incident is active and on this road

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.traffic import apply_incident_effects


class ApplyIncidentEffectsBranchTest(unittest.TestCase):

    def test_not_counted(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # New branches: 1F, 2F, 3T, 4F
        data = sample(incidents=[incident("N1", "R3", active=False)])
        # Expected: {"road_id": "R3", "base": 2, "extra": 0, "score": 2}
        # Actual: {"road_id": "R3", "base": 2, "extra": 0, "score": 2}
        result = apply_incident_effects(data, "R3")
        self.assertEqual(
            result, {"road_id": "R3", "base": 2, "extra": 0, "score": 2}
        )

    def test_no_data(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # New branches: 2T, 3F
        data = sample(traffic=[], incidents=[])
        # Expected: {"road_id": "R1", "base": 0, "extra": 0, "score": 0}
        # Actual: {"road_id": "R1", "base": 0, "extra": 0, "score": 0}
        result = apply_incident_effects(data, "R1")
        self.assertEqual(
            result, {"road_id": "R1", "base": 0, "extra": 0, "score": 0}
        )

    def test_no_road(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            apply_incident_effects(data, "R8")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_counted(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # New branches: 4T
        data = sample(incidents=[incident("N1", "R3")])
        # Expected: {"road_id": "R3", "base": 2, "extra": 1, "score": 3}
        # Actual: {"road_id": "R3", "base": 2, "extra": 1, "score": 3}
        result = apply_incident_effects(data, "R3")
        self.assertEqual(
            result, {"road_id": "R3", "base": 2, "extra": 1, "score": 3}
        )


if __name__ == "__main__":
    unittest.main()

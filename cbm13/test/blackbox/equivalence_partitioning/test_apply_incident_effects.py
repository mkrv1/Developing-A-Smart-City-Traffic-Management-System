"""Black-box testing, equivalence partitioning.

Function: traffic_app.traffic.apply_incident_effects
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Road: existing / unknown.
    Level: none / low / medium / high.
    Active incidents: none / some / enough to pass the cap.
"""

import unittest

from testing_helpers import sample
from traffic_app.traffic import apply_incident_effects


class ApplyIncidentEffectsEquivalencePartitioningTest(unittest.TestCase):

    def test_medium_one_incident(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Class: valid, medium, one active incident
        data = sample()
        # Expected: {"road_id": "R1", "base": 2, "extra": 1, "score": 3}
        # Actual: {"road_id": "R1", "base": 2, "extra": 1, "score": 3}
        result = apply_incident_effects(data, "R1")
        self.assertEqual(
            result, {"road_id": "R1", "base": 2, "extra": 1, "score": 3}
        )

    def test_high_one_incident(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Class: valid, high, one active incident
        data = sample()
        # Expected: {"road_id": "R4", "base": 3, "extra": 1, "score": 4}
        # Actual: {"road_id": "R4", "base": 3, "extra": 1, "score": 4}
        result = apply_incident_effects(data, "R4")
        self.assertEqual(
            result, {"road_id": "R4", "base": 3, "extra": 1, "score": 4}
        )

    def test_resolved_incident(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Class: valid, low, only a resolved incident
        data = sample()
        # Expected: {"road_id": "R2", "base": 1, "extra": 0, "score": 1}
        # Actual: {"road_id": "R2", "base": 1, "extra": 0, "score": 1}
        result = apply_incident_effects(data, "R2")
        self.assertEqual(
            result, {"road_id": "R2", "base": 1, "extra": 0, "score": 1}
        )

    def test_no_data(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Class: valid, no level, no incidents
        data = sample()
        # Expected: {"road_id": "R7", "base": 0, "extra": 0, "score": 0}
        # Actual: {"road_id": "R7", "base": 0, "extra": 0, "score": 0}
        result = apply_incident_effects(data, "R7")
        self.assertEqual(
            result, {"road_id": "R7", "base": 0, "extra": 0, "score": 0}
        )

    def test_unknown_road(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Class: invalid, road unknown
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            apply_incident_effects(data, "R9")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()

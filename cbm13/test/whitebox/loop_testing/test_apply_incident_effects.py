"""White-box testing, loop testing.

Function: traffic_app.traffic.apply_incident_effects
Tool: unittest, coverage.py

Loop under test: for incident in incidents, n incidents.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.traffic import apply_incident_effects


class ApplyIncidentEffectsLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Passes through the loop: 0
        data = sample(incidents=[])
        # Expected: result["extra"] is 0
        # Actual: result["extra"] is 0
        result = apply_incident_effects(data, "R1")
        self.assertEqual(result["extra"], 0)

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Passes through the loop: 1
        data = sample(incidents=[incident("N1")])
        # Expected: result["extra"] is 1
        # Actual: result["extra"] is 1
        result = apply_incident_effects(data, "R1")
        self.assertEqual(result["extra"], 1)

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Passes through the loop: 2
        data = sample(incidents=[incident("N1"), incident("N2")])
        # Expected: result["extra"] is 2
        # Actual: result["extra"] is 2
        result = apply_incident_effects(data, "R1")
        self.assertEqual(result["extra"], 2)

    def test_passes_many(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Passes through the loop: n = 4, one is on this road
        data = sample()
        # Expected: result["extra"] is 1
        # Actual: result["extra"] is 1
        result = apply_incident_effects(data, "R1")
        self.assertEqual(result["extra"], 1)


if __name__ == "__main__":
    unittest.main()

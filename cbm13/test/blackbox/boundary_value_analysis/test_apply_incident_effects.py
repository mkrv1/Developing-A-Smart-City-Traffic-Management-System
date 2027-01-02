"""Black-box testing, boundary value analysis.

Function: traffic_app.traffic.apply_incident_effects
Tool: unittest, coverage.py

Range: score, output range 0 to 5 (a = 0, b = 5); R4 has a base of 3.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.traffic import apply_incident_effects


class ApplyIncidentEffectsBoundaryValueAnalysisTest(unittest.TestCase):

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Boundary value: a itself: no data, no incidents
        data = sample()
        # Expected: result["score"] is 0
        # Actual: result["score"] is 0
        result = apply_incident_effects(data, "R7")
        self.assertEqual(result["score"], 0)

    def test_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Boundary value: just above a: 1
        data = sample(incidents=[incident("N1", "R7")])
        # Expected: result["score"] is 1
        # Actual: result["score"] is 1
        result = apply_incident_effects(data, "R7")
        self.assertEqual(result["score"], 1)

    def test_just_below_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Boundary value: just below b: 3 + 1
        data = sample(incidents=[incident("N1", "R4")])
        # Expected: result["score"] is 4
        # Actual: result["score"] is 4
        result = apply_incident_effects(data, "R4")
        self.assertEqual(result["score"], 4)

    def test_at_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Boundary value: b itself: 3 + 2
        data = sample(incidents=[incident("N1", "R4"), incident("N2", "R4")])
        # Expected: result["score"] is 5
        # Actual: result["score"] is 5
        result = apply_incident_effects(data, "R4")
        self.assertEqual(result["score"], 5)

    def test_just_above_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Boundary value: just above b: 3 + 3 is capped at 5
        data = sample(incidents=[incident(f"N{n}", "R4") for n in range(1, 4)])
        # Expected: result["score"] is 5
        # Actual: result["score"] is 5
        result = apply_incident_effects(data, "R4")
        self.assertEqual(result["score"], 5)

    def test_high_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Boundary value: random high value above b: 3 + 9 is capped at 5
        data = sample(
            incidents=[incident(f"N{n}", "R4") for n in range(1, 10)]
        )
        # Expected: result["score"] is 5
        # Actual: result["score"] is 5
        result = apply_incident_effects(data, "R4")
        self.assertEqual(result["score"], 5)


if __name__ == "__main__":
    unittest.main()

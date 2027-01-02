"""Black-box testing, equivalence partitioning.

Function: traffic_app.incidents.route_penalty
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Road: existing / unknown.
    Active incidents: none / low / medium / high / mixed.
    Resolved incidents: none / some.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import route_penalty


class RoutePenaltyEquivalencePartitioningTest(unittest.TestCase):

    def test_medium(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Class: valid, one medium
        data = sample()
        # Expected: 1.0
        # Actual: 1.0
        result = route_penalty(data, "R1")
        self.assertEqual(result, 1.0)

    def test_low(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Class: valid, one low
        data = sample()
        # Expected: 0.5
        # Actual: 0.5
        result = route_penalty(data, "R6")
        self.assertEqual(result, 0.5)

    def test_high(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Class: valid, one high: blocked
        data = sample()
        # Expected: None
        # Actual: None
        result = route_penalty(data, "R4")
        self.assertIsNone(result)

    def test_resolved_only(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Class: valid, only a resolved incident
        data = sample()
        # Expected: 0.0
        # Actual: 0.0
        result = route_penalty(data, "R2")
        self.assertEqual(result, 0.0)

    def test_low_and_medium(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Class: valid, low + medium
        data = sample(
            incidents=[incident("N1"), incident("N2", severity="medium")]
        )
        # Expected: 1.5
        # Actual: 1.5
        result = route_penalty(data, "R1")
        self.assertEqual(result, 1.5)

    def test_low_and_high(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Class: valid, low + high: blocked
        data = sample(
            incidents=[incident("N1"), incident("N2", severity="high")]
        )
        # Expected: None
        # Actual: None
        result = route_penalty(data, "R1")
        self.assertIsNone(result)

    def test_resolved_high(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Class: valid, high but resolved
        data = sample(
            incidents=[incident("N1", severity="high", active=False)]
        )
        # Expected: 0.0
        # Actual: 0.0
        result = route_penalty(data, "R1")
        self.assertEqual(result, 0.0)

    def test_unknown_road(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Class: invalid, road unknown
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            route_penalty(data, "R9")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()

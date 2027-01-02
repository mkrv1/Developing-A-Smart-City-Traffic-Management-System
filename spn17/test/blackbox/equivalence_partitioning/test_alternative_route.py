"""Black-box testing, equivalence partitioning.

Function: traffic_app.routes.alternative_route
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Routes: none / one / two / several.
    Start and end: valid / invalid.
"""

import unittest

from testing_helpers import sample
from traffic_app.routes import alternative_route


class AlternativeRouteEquivalencePartitioningTest(unittest.TestCase):

    def test_several(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Class: valid, several routes
        data = sample()
        # Expected: {"roads": ["R3"], "score": 3.75}
        # Actual: {"roads": ["R3"], "score": 3.75}
        result = alternative_route(data, "I1", "I3")
        self.assertEqual(result, {"roads": ["R3"], "score": 3.75})

    def test_none(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Class: valid, no route
        data = sample(roads=[])
        # Expected: None
        # Actual: None
        result = alternative_route(data, "I1", "I2")
        self.assertIsNone(result)

    def test_unknown_place(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Class: invalid, start unknown
        data = sample()
        # Expected: ValueError containing "Unknown intersection"
        # Actual: ValueError: Unknown intersection: I9.
        with self.assertRaisesRegex(ValueError, "Unknown intersection"):
            alternative_route(data, "I9", "I1")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()

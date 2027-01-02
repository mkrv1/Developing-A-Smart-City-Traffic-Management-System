"""Black-box testing, equivalence partitioning.

Function: traffic_app.routes.best_route
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Routes: none / one / several.
    Scores: different / tie.
    Start and end: valid / invalid.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import best_route


class BestRouteEquivalencePartitioningTest(unittest.TestCase):

    def test_several(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Class: valid, several, different scores
        data = sample()
        # Expected: {"roads": ["R1", "R2"], "score": 3.6}
        # Actual: {"roads": ["R1", "R2"], "score": 3.6}
        result = best_route(data, "I1", "I3")
        self.assertEqual(result, {"roads": ["R1", "R2"], "score": 3.6})

    def test_one(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Class: valid, one route
        data = sample(roads=[road("R3", "I1", "I3", 2.0)])
        # Expected: {"roads": ["R3"], "score": 3.0}
        # Actual: {"roads": ["R3"], "score": 3.0}
        result = best_route(data, "I1", "I3")
        self.assertEqual(result, {"roads": ["R3"], "score": 3.0})

    def test_tie(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Class: valid, tie: fewer roads wins
        data = sample(
            roads=[
                road("R1", "I1", "I2", 1),
                road("R2", "I2", "I3", 1),
                road("R9", "I1", "I3", 2),
            ],
            traffic=[],
            incidents=[],
        )
        # Expected: {"roads": ["R9"], "score": 2.0}
        # Actual: {"roads": ["R9"], "score": 2.0}
        result = best_route(data, "I1", "I3")
        self.assertEqual(result, {"roads": ["R9"], "score": 2.0})

    def test_none(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Class: valid, no route
        data = sample(roads=[])
        # Expected: None
        # Actual: None
        result = best_route(data, "I1", "I3")
        self.assertIsNone(result)

    def test_unknown_place(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Class: invalid, end unknown
        data = sample()
        # Expected: ValueError containing "Unknown intersection"
        # Actual: ValueError: Unknown intersection: I9.
        with self.assertRaisesRegex(ValueError, "Unknown intersection"):
            best_route(data, "I1", "I9")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_same_place(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Class: invalid, start = end
        data = sample()
        # Expected: ValueError containing "are the same"
        # Actual: ValueError: Start and end are the same.
        with self.assertRaisesRegex(ValueError, "are the same"):
            best_route(data, "I1", "I1")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()

"""Black-box testing, category partition.

Function: traffic_app.routes.best_route
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/best_route. TSLgenerator turned it into the 6
test frames in tsl/best_route.tsl. Each test below is one of those frames with
real values.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import best_route


class BestRouteCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_unknown_place(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Test frame: 1 <error> Places = unknown place
        data = sample()
        # Expected: ValueError containing "Unknown intersection"
        # Actual: ValueError: Unknown intersection: I9.
        with self.assertRaisesRegex(ValueError, "Unknown intersection"):
            best_route(data, "I1", "I9")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_same_place(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Test frame: 2 <error> Places = same place
        data = sample()
        # Expected: ValueError containing "are the same"
        # Actual: ValueError: Start and end are the same.
        with self.assertRaisesRegex(ValueError, "are the same"):
            best_route(data, "I1", "I1")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_3_no_route(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Test frame: 3 <single> Routes = no route
        data = sample(roads=[])
        # Expected: None
        # Actual: None
        result = best_route(data, "I1", "I3")
        self.assertIsNone(result)

    def test_frame_4_one_route(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Test frame: 4 <single> Routes = one route
        data = sample(roads=[road("R3", "I1", "I3", 2.0)])
        # Expected: {"roads": ["R3"], "score": 3.0}
        # Actual: {"roads": ["R3"], "score": 3.0}
        result = best_route(data, "I1", "I3")
        self.assertEqual(result, {"roads": ["R3"], "score": 3.0})

    def test_frame_5_different_known_places_several_routes_different_scor(
        self,
    ):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Test frame: 5 Places = different known places, Routes = several
        #   routes, Scores = different scores
        data = sample()
        # Expected: {"roads": ["R1", "R2"], "score": 3.6}
        # Actual: {"roads": ["R1", "R2"], "score": 3.6}
        result = best_route(data, "I1", "I3")
        self.assertEqual(result, {"roads": ["R1", "R2"], "score": 3.6})

    def test_frame_6_different_known_places_several_routes_tie(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Test frame: 6 Places = different known places, Routes = several
        #   routes, Scores = tie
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


if __name__ == "__main__":
    unittest.main()

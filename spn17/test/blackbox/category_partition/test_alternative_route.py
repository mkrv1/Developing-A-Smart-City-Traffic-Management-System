"""Black-box testing, category partition.

Function: traffic_app.routes.alternative_route
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/alternative_route. TSLgenerator turned it into
the 6 test frames in tsl/alternative_route.tsl. Each test below is one of those
frames with real values.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import alternative_route


class AlternativeRouteCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_unknown_place(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Test frame: 1 <error> Places = unknown place
        data = sample()
        # Expected: ValueError containing "Unknown intersection"
        # Actual: ValueError: Unknown intersection: I9.
        with self.assertRaisesRegex(ValueError, "Unknown intersection"):
            alternative_route(data, "I9", "I1")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_same_place(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Test frame: 2 <error> Places = same place
        data = sample()
        # Expected: ValueError containing "are the same"
        # Actual: ValueError: Start and end are the same.
        with self.assertRaisesRegex(ValueError, "are the same"):
            alternative_route(data, "I2", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_3_different_known_places_no_route(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Test frame: 3 Places = different known places, Routes = no route
        data = sample(roads=[])
        # Expected: None
        # Actual: None
        result = alternative_route(data, "I1", "I2")
        self.assertIsNone(result)

    def test_frame_4_different_known_places_one_route(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Test frame: 4 Places = different known places, Routes = one route
        data = sample(roads=[road("R1")])
        # Expected: None
        # Actual: None
        result = alternative_route(data, "I1", "I2")
        self.assertIsNone(result)

    def test_frame_5_different_known_places_two_routes(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Test frame: 5 Places = different known places, Routes = two routes
        data = sample(
            roads=[road("R1"), road("R2", distance=5)],
            traffic=[],
            incidents=[],
        )
        # Expected: {"roads": ["R2"], "score": 5.0}
        # Actual: {"roads": ["R2"], "score": 5.0}
        result = alternative_route(data, "I1", "I2")
        self.assertEqual(result, {"roads": ["R2"], "score": 5.0})

    def test_frame_6_different_known_places_several_routes(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Test frame: 6 Places = different known places, Routes = several
        #   routes
        data = sample()
        # Expected: {"roads": ["R3"], "score": 3.75}
        # Actual: {"roads": ["R3"], "score": 3.75}
        result = alternative_route(data, "I1", "I3")
        self.assertEqual(result, {"roads": ["R3"], "score": 3.75})


if __name__ == "__main__":
    unittest.main()

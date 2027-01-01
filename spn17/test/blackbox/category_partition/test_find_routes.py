"""Black-box testing, category partition.

Function: traffic_app.routes.find_routes
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/find_routes. TSLgenerator turned it into the 9
test frames in tsl/find_routes.tsl. Each test below is one of those frames with
real values.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import find_routes


class FindRoutesCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_unknown_start(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Test frame: 1 <error> Start = unknown start
        data = sample()
        # Expected: ValueError containing "Unknown intersection: I9"
        # Actual: ValueError: Unknown intersection: I9.
        with self.assertRaisesRegex(ValueError, "Unknown intersection: I9"):
            find_routes(data, "I9", "I1")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_unknown_end(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Test frame: 2 <error> End = unknown end
        data = sample()
        # Expected: ValueError containing "Unknown intersection: I9"
        # Actual: ValueError: Unknown intersection: I9.
        with self.assertRaisesRegex(ValueError, "Unknown intersection: I9"):
            find_routes(data, "I1", "I9")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_3_same_as_start(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Test frame: 3 <error> End = same as start
        data = sample()
        # Expected: ValueError containing "are the same"
        # Actual: ValueError: Start and end are the same.
        with self.assertRaisesRegex(ValueError, "are the same"):
            find_routes(data, "I1", "I1")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_4_known_other_place_no_route_nothing_blocked(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Test frame: 4 Start = known, End = other place, Routes = no route,
        #   Blocked road = nothing blocked
        data = sample(roads=[road("R1")])
        # Expected: []
        # Actual: []
        result = find_routes(data, "I1", "I3")
        self.assertEqual(result, [])

    def test_frame_5_known_other_place_no_route_one_road_blocked(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Test frame: 5 Start = known, End = other place, Routes = no route,
        #   Blocked road = one road blocked
        data = sample(roads=[road("R4", "I3", "I4")])
        # Expected: []
        # Actual: []
        result = find_routes(data, "I3", "I4")
        self.assertEqual(result, [])

    def test_frame_6_known_other_place_one_route_nothing_blocked(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Test frame: 6 Start = known, End = other place, Routes = one route,
        #   Blocked road = nothing blocked
        data = sample(roads=[road("R1"), road("R2", "I2", "I3")])
        # Expected: [["R1", "R2"]]
        # Actual: [["R1", "R2"]]
        result = find_routes(data, "I1", "I3")
        self.assertEqual(result, [["R1", "R2"]])

    def test_frame_7_known_other_place_one_route_one_road_blocked(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Test frame: 7 Start = known, End = other place, Routes = one route,
        #   Blocked road = one road blocked
        data = sample(roads=[road("R1"), road("R4")])
        # Expected: [["R1"]]
        # Actual: [["R1"]]
        result = find_routes(data, "I1", "I2")
        self.assertEqual(result, [["R1"]])

    def test_frame_8_known_other_place_several_routes_nothing_blocked(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Test frame: 8 Start = known, End = other place, Routes = several
        #   routes, Blocked road = nothing blocked
        data = sample(incidents=[])
        # Expected: ["R4"] in result is True
        # Actual: ["R4"] in result is True
        result = find_routes(data, "I3", "I4")
        self.assertIn(["R4"], result)
        self.assertEqual(len(result), 5)

    def test_frame_9_known_other_place_several_routes_one_road_blocked(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Test frame: 9 Start = known, End = other place, Routes = several
        #   routes, Blocked road = one road blocked
        data = sample()
        # Expected: [["R3"], ["R1", "R2"], ["R7", "R6", "R5", "R2"]]
        # Actual: [["R3"], ["R1", "R2"], ["R7", "R6", "R5", "R2"]]
        result = find_routes(data, "I1", "I3")
        self.assertEqual(
            result, [["R3"], ["R1", "R2"], ["R7", "R6", "R5", "R2"]]
        )


if __name__ == "__main__":
    unittest.main()

"""Black-box testing, boundary value analysis.

Function: traffic_app.roads.filter_roads
Tool: unittest, coverage.py

Range: distance limits, valid range 0 or more (a = 0), both limits inclusive;
the test road is 5 km.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import filter_roads


class FilterRoadsBoundaryValueAnalysisTest(unittest.TestCase):

    def test_limit_low_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Boundary value: random low value less than a: -8
        data = sample(roads=[road("R1", distance=5)])
        # Expected: ValueError containing "cannot be negative"
        # Actual: ValueError: Minimum distance cannot be negative.
        with self.assertRaisesRegex(ValueError, "cannot be negative"):
            filter_roads(data, min_distance=-8)
        # Nothing was changed.
        self.assertEqual(data, sample(roads=[road("R1", distance=5)]))

    def test_limit_just_below_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Boundary value: just below a: -0.01
        data = sample(roads=[road("R1", distance=5)])
        # Expected: ValueError containing "cannot be negative"
        # Actual: ValueError: Minimum distance cannot be negative.
        with self.assertRaisesRegex(ValueError, "cannot be negative"):
            filter_roads(data, min_distance=-0.01)
        # Nothing was changed.
        self.assertEqual(data, sample(roads=[road("R1", distance=5)]))

    def test_limit_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Boundary value: a itself: 0
        data = sample(roads=[road("R1", distance=5)])
        # Expected: IDs ["R1"]
        # Actual: IDs ["R1"]
        result = filter_roads(data, min_distance=0)
        self.assertEqual([item["id"] for item in result], ["R1"])

    def test_limit_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Boundary value: just above a: 0.01
        data = sample(roads=[road("R1", distance=5)])
        # Expected: IDs ["R1"]
        # Actual: IDs ["R1"]
        result = filter_roads(data, min_distance=0.01)
        self.assertEqual([item["id"] for item in result], ["R1"])

    def test_maximum_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Boundary value: maximum at a: 0
        data = sample(roads=[road("R1", distance=5)])
        # Expected: []
        # Actual: []
        result = filter_roads(data, max_distance=0)
        self.assertEqual(result, [])

    def test_maximum_just_below_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Boundary value: maximum just below a: -0.01
        data = sample(roads=[road("R1", distance=5)])
        # Expected: ValueError containing "cannot be negative"
        # Actual: ValueError: Maximum distance cannot be negative.
        with self.assertRaisesRegex(ValueError, "cannot be negative"):
            filter_roads(data, max_distance=-0.01)
        # Nothing was changed.
        self.assertEqual(data, sample(roads=[road("R1", distance=5)]))

    def test_minimum_just_below_road(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Boundary value: minimum just below 5 km: 4.99
        data = sample(roads=[road("R1", distance=5)])
        # Expected: IDs ["R1"]
        # Actual: IDs ["R1"]
        result = filter_roads(data, min_distance=4.99)
        self.assertEqual([item["id"] for item in result], ["R1"])

    def test_minimum_at_road(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Boundary value: minimum exactly 5 km
        data = sample(roads=[road("R1", distance=5)])
        # Expected: IDs ["R1"]
        # Actual: IDs ["R1"]
        result = filter_roads(data, min_distance=5)
        self.assertEqual([item["id"] for item in result], ["R1"])

    def test_minimum_just_above_road(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Boundary value: minimum just above 5 km: 5.01
        data = sample(roads=[road("R1", distance=5)])
        # Expected: []
        # Actual: []
        result = filter_roads(data, min_distance=5.01)
        self.assertEqual(result, [])

    def test_maximum_just_below_road(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Boundary value: maximum just below 5 km: 4.99
        data = sample(roads=[road("R1", distance=5)])
        # Expected: []
        # Actual: []
        result = filter_roads(data, max_distance=4.99)
        self.assertEqual(result, [])

    def test_maximum_at_road(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Boundary value: maximum exactly 5 km
        data = sample(roads=[road("R1", distance=5)])
        # Expected: IDs ["R1"]
        # Actual: IDs ["R1"]
        result = filter_roads(data, max_distance=5)
        self.assertEqual([item["id"] for item in result], ["R1"])

    def test_maximum_just_above_road(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Boundary value: maximum just above 5 km: 5.01
        data = sample(roads=[road("R1", distance=5)])
        # Expected: IDs ["R1"]
        # Actual: IDs ["R1"]
        result = filter_roads(data, max_distance=5.01)
        self.assertEqual([item["id"] for item in result], ["R1"])

    def test_equal_limits(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Boundary value: minimum = maximum
        data = sample(roads=[road("R1", distance=5)])
        # Expected: IDs ["R1"]
        # Actual: IDs ["R1"]
        result = filter_roads(data, min_distance=5, max_distance=5)
        self.assertEqual([item["id"] for item in result], ["R1"])

    def test_crossed_limits(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Boundary value: minimum just above maximum
        data = sample(roads=[road("R1", distance=5)])
        # Expected: ValueError containing "cannot be greater"
        # Actual: ValueError: Minimum distance cannot be greater than maximum
        #   distance.
        with self.assertRaisesRegex(ValueError, "cannot be greater"):
            filter_roads(data, min_distance=5.01, max_distance=5)
        # Nothing was changed.
        self.assertEqual(data, sample(roads=[road("R1", distance=5)]))


if __name__ == "__main__":
    unittest.main()

"""Black-box testing, category partition.

Function: traffic_app.roads.filter_roads
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/filter_roads. TSLgenerator turned it into the 12
test frames in tsl/filter_roads.tsl. Each test below is one of those frames
with real values.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import filter_roads


class FilterRoadsCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_unknown(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Test frame: 1 <error> Intersection = unknown
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Intersection I9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            filter_roads(data, "I9")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_negative(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Test frame: 2 <error> Minimum = negative
        data = sample()
        # Expected: ValueError containing "cannot be negative"
        # Actual: ValueError: Minimum distance cannot be negative.
        with self.assertRaisesRegex(ValueError, "cannot be negative"):
            filter_roads(data, min_distance=-1)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_3_not_a_number(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Test frame: 3 <error> Maximum = not a number
        data = sample()
        # Expected: ValueError containing "must be a number"
        # Actual: ValueError: Maximum distance must be a number.
        with self.assertRaisesRegex(ValueError, "must be a number"):
            filter_roads(data, max_distance="far")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_4_below_minimum(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Test frame: 4 <error> Maximum = below minimum
        data = sample()
        # Expected: ValueError containing "cannot be greater"
        # Actual: ValueError: Minimum distance cannot be greater than maximum
        #   distance.
        with self.assertRaisesRegex(ValueError, "cannot be greater"):
            filter_roads(data, min_distance=3, max_distance=2)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_5_any_no_minimum_no_maximum(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Test frame: 5 Intersection = any, Minimum = no minimum, Maximum = no
        #   maximum
        data = sample()
        # Expected: IDs ["R1", "R2", "R3", "R4", "R5", "R6", "R7"]
        # Actual: IDs ["R1", "R2", "R3", "R4", "R5", "R6", "R7"]
        result = filter_roads(data)
        self.assertEqual(
            [item["id"] for item in result],
            ["R1", "R2", "R3", "R4", "R5", "R6", "R7"],
        )

    def test_frame_6_any_no_minimum_valid_maximum(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Test frame: 6 Intersection = any, Minimum = no minimum, Maximum =
        #   valid maximum
        data = sample()
        # Expected: IDs ["R1", "R2"]
        # Actual: IDs ["R1", "R2"]
        result = filter_roads(data, max_distance=1.2)
        self.assertEqual([item["id"] for item in result], ["R1", "R2"])

    def test_frame_7_any_valid_minimum_no_maximum(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Test frame: 7 Intersection = any, Minimum = valid minimum, Maximum =
        #   no maximum
        data = sample()
        # Expected: IDs ["R6", "R7"]
        # Actual: IDs ["R6", "R7"]
        result = filter_roads(data, min_distance=3.0)
        self.assertEqual([item["id"] for item in result], ["R6", "R7"])

    def test_frame_8_any_valid_minimum_valid_maximum(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Test frame: 8 Intersection = any, Minimum = valid minimum, Maximum =
        #   valid maximum
        data = sample()
        # Expected: IDs ["R5"]
        # Actual: IDs ["R5"]
        result = filter_roads(data, min_distance=2.0, max_distance=2.0)
        self.assertEqual([item["id"] for item in result], ["R5"])

    def test_frame_9_known_no_minimum_no_maximum(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Test frame: 9 Intersection = known, Minimum = no minimum, Maximum =
        #   no maximum
        data = sample()
        # Expected: IDs ["R6", "R7"]
        # Actual: IDs ["R6", "R7"]
        result = filter_roads(data, "I5")
        self.assertEqual([item["id"] for item in result], ["R6", "R7"])

    def test_frame_10_known_no_minimum_valid_maximum(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Test frame: 10 Intersection = known, Minimum = no minimum, Maximum =
        #   valid maximum
        data = sample()
        # Expected: IDs ["R1", "R3"]
        # Actual: IDs ["R1", "R3"]
        result = filter_roads(data, "I1", max_distance=3)
        self.assertEqual([item["id"] for item in result], ["R1", "R3"])

    def test_frame_11_known_valid_minimum_no_maximum(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Test frame: 11 Intersection = known, Minimum = valid minimum, Maximum
        #   = no maximum
        data = sample()
        # Expected: IDs ["R3", "R7"]
        # Actual: IDs ["R3", "R7"]
        result = filter_roads(data, "I1", min_distance=2)
        self.assertEqual([item["id"] for item in result], ["R3", "R7"])

    def test_frame_12_known_valid_minimum_valid_maximum(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Test frame: 12 Intersection = known, Minimum = valid minimum, Maximum
        #   = valid maximum
        data = sample()
        # Expected: IDs ["R1", "R3"]
        # Actual: IDs ["R1", "R3"]
        result = filter_roads(data, "I1", 1, 3)
        self.assertEqual([item["id"] for item in result], ["R1", "R3"])


if __name__ == "__main__":
    unittest.main()

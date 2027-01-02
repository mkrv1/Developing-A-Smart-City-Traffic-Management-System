"""Black-box testing, category partition.

Function: traffic_app.traffic.rank_congested_roads
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/rank_congested_roads. TSLgenerator turned it into
the 10 test frames in tsl/rank_congested_roads.tsl. Each test below is one of
those frames with real values.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.traffic import rank_congested_roads


class RankCongestedRoadsCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_zero(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Test frame: 1 <error> Limit = zero
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Limit must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            rank_congested_roads(data, 0)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_negative(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Test frame: 2 <error> Limit = negative
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Limit must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            rank_congested_roads(data, -1)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_3_not_whole(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Test frame: 3 <error> Limit = not whole
        data = sample()
        # Expected: ValueError containing "whole number"
        # Actual: ValueError: Limit must be a whole number.
        with self.assertRaisesRegex(ValueError, "whole number"):
            rank_congested_roads(data, 2.0)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_4_true_or_false(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Test frame: 4 <error> Limit = True or False
        data = sample()
        # Expected: ValueError containing "whole number"
        # Actual: ValueError: Limit must be a whole number.
        with self.assertRaisesRegex(ValueError, "whole number"):
            rank_congested_roads(data, True)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_5_not_given_different(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Test frame: 5 Limit = not given, Scores = different
        data = sample(roads=[road("R1"), road("R2")], incidents=[])
        # Expected: [item["road_id"] for item in result] is ["R1", "R2"]
        # Actual: [item["road_id"] for item in result] is ["R1", "R2"]
        result = rank_congested_roads(data)
        self.assertEqual([item["road_id"] for item in result], ["R1", "R2"])

    def test_frame_6_not_given_some_equal(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Test frame: 6 Limit = not given, Scores = some equal
        data = sample()
        # Expected: [item["road_id"] for item in result] is ["R4", "R1", "R3",
        #   "R2", "R5", "R6", "R7"]
        # Actual: [item["road_id"] for item in result] is ["R4", "R1", "R3",
        #   "R2", "R5", "R6", "R7"]
        result = rank_congested_roads(data)
        self.assertEqual(
            [item["road_id"] for item in result],
            ["R4", "R1", "R3", "R2", "R5", "R6", "R7"],
        )

    def test_frame_7_below_number_of_roads_different(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Test frame: 7 Limit = below number of roads, Scores = different
        data = sample()
        # Expected: [item["score"] for item in result] is [4, 3]
        # Actual: [item["score"] for item in result] is [4, 3]
        result = rank_congested_roads(data, 2)
        self.assertEqual([item["score"] for item in result], [4, 3])

    def test_frame_8_below_number_of_roads_some_equal(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Test frame: 8 Limit = below number of roads, Scores = some equal
        data = sample()
        # Expected: [item["road_id"] for item in result] is ["R4", "R1", "R3",
        #   "R2"]
        # Actual: [item["road_id"] for item in result] is ["R4", "R1", "R3",
        #   "R2"]
        result = rank_congested_roads(data, 4)
        self.assertEqual(
            [item["road_id"] for item in result], ["R4", "R1", "R3", "R2"]
        )

    def test_frame_9_above_number_of_roads_different(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Test frame: 9 Limit = above number of roads, Scores = different
        data = sample(roads=[road("R1"), road("R2")], incidents=[])
        # Expected: len(result) is 2
        # Actual: len(result) is 2
        result = rank_congested_roads(data, 3)
        self.assertEqual(len(result), 2)

    def test_frame_10_above_number_of_roads_some_equal(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Test frame: 10 Limit = above number of roads, Scores = some equal
        data = sample()
        # Expected: len(result) is 7
        # Actual: len(result) is 7
        result = rank_congested_roads(data, 50)
        self.assertEqual(len(result), 7)


if __name__ == "__main__":
    unittest.main()

"""Black-box testing, category partition.

Function: traffic_app.traffic.get_road_traffic
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/get_road_traffic. TSLgenerator turned it into the
6 test frames in tsl/get_road_traffic.tsl. Each test below is one of those
frames with real values.
"""

import unittest

from testing_helpers import record, sample
from traffic_app.traffic import get_road_traffic


class GetRoadTrafficCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_unknown(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Test frame: 1 <error> Road = unknown
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            get_road_traffic(data, "R9")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_none(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Test frame: 2 <single> Records for the road = none
        data = sample()
        # Expected: None
        # Actual: None
        result = get_road_traffic(data, "R6")
        self.assertIsNone(result)

    def test_frame_3_one(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Test frame: 3 <single> Records for the road = one
        data = sample()
        # Expected: result["level"] is "low"
        # Actual: result["level"] is "low"
        result = get_road_traffic(data, "R2")
        self.assertEqual(result["level"], "low")

    def test_frame_4_existing_several_newest_last(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Test frame: 4 Road = existing, Records for the road = several, Order
        #   = newest last
        data = sample()
        # Expected: result["level"] is "medium"
        # Actual: result["level"] is "medium"
        result = get_road_traffic(data, "R1")
        self.assertEqual(result["level"], "medium")

    def test_frame_5_existing_several_newest_first(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Test frame: 5 Road = existing, Records for the road = several, Order
        #   = newest first
        data = sample(
            traffic=[
                record("R1", "high", "10:00"),
                record("R1", "low", "09:00"),
            ]
        )
        # Expected: result["level"] is "high"
        # Actual: result["level"] is "high"
        result = get_road_traffic(data, "R1")
        self.assertEqual(result["level"], "high")

    def test_frame_6_existing_several_same_time(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Test frame: 6 Road = existing, Records for the road = several, Order
        #   = same time
        data = sample(traffic=[record("R1", "high"), record("R1", "low")])
        # Expected: result["level"] is "low"
        # Actual: result["level"] is "low"
        result = get_road_traffic(data, "R1")
        self.assertEqual(result["level"], "low")


if __name__ == "__main__":
    unittest.main()

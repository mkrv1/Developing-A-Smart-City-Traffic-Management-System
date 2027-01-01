"""Black-box testing, category partition.

Function: traffic_app.routes.score_route
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/score_route. TSLgenerator turned it into the 20
test frames in tsl/score_route.tsl. Each test below is one of those frames with
real values.
"""

import unittest

from testing_helpers import incident, record, sample
from traffic_app.routes import score_route


class ScoreRouteCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_several_not_joined(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Test frame: 1 <error> Route = several not joined
        data = sample()
        # Expected: ValueError containing "R1 and R6 do not connect"
        # Actual: ValueError: Roads R1 and R6 do not connect.
        with self.assertRaisesRegex(ValueError, "R1 and R6 do not connect"):
            score_route(data, ["R1", "R6"])
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_empty(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Test frame: 2 <error> Route = empty
        data = sample()
        # Expected: ValueError containing "at least one road"
        # Actual: ValueError: A route needs at least one road.
        with self.assertRaisesRegex(ValueError, "at least one road"):
            score_route(data, [])
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_3_unknown(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Test frame: 3 <error> Road = unknown
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            score_route(data, ["R9"])
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_4_blocked(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Test frame: 4 <error> Road = blocked
        data = sample()
        # Expected: ValueError containing "blocked by an incident"
        # Actual: ValueError: Road R4 is blocked by an incident.
        with self.assertRaisesRegex(ValueError, "blocked by an incident"):
            score_route(data, ["R4"])
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_5_one_road_open_no_data_no_penalty(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Test frame: 5 Route = one road, Road = open, Traffic = no data,
        #   Penalty = no penalty
        data = sample()
        # Expected: 6.5
        # Actual: 6.5
        result = score_route(data, ["R7"])
        self.assertEqual(result, 6.5)

    def test_frame_6_one_road_open_no_data_a_penalty(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Test frame: 6 Route = one road, Road = open, Traffic = no data,
        #   Penalty = a penalty
        data = sample()
        # Expected: 3.5
        # Actual: 3.5
        result = score_route(data, ["R6"])
        self.assertEqual(result, 3.5)

    def test_frame_7_one_road_open_low_no_penalty(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Test frame: 7 Route = one road, Road = open, Traffic = low, Penalty =
        #   no penalty
        data = sample()
        # Expected: 2.0
        # Actual: 2.0
        result = score_route(data, ["R5"])
        self.assertEqual(result, 2.0)

    def test_frame_8_one_road_open_low_a_penalty(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Test frame: 8 Route = one road, Road = open, Traffic = low, Penalty =
        #   a penalty
        data = sample(incidents=[incident("N1", "R5")])
        # Expected: 2.5
        # Actual: 2.5
        result = score_route(data, ["R5"])
        self.assertEqual(result, 2.5)

    def test_frame_9_one_road_open_medium_no_penalty(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Test frame: 9 Route = one road, Road = open, Traffic = medium,
        #   Penalty = no penalty
        data = sample()
        # Expected: 3.75
        # Actual: 3.75
        result = score_route(data, ["R3"])
        self.assertEqual(result, 3.75)

    def test_frame_10_one_road_open_medium_a_penalty(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Test frame: 10 Route = one road, Road = open, Traffic = medium,
        #   Penalty = a penalty
        data = sample()
        # Expected: 2.8
        # Actual: 2.8
        result = score_route(data, ["R1"])
        self.assertEqual(result, 2.8)

    def test_frame_11_one_road_open_high_no_penalty(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Test frame: 11 Route = one road, Road = open, Traffic = high, Penalty
        #   = no penalty
        data = sample(incidents=[])
        # Expected: 3.0
        # Actual: 3.0
        result = score_route(data, ["R4"])
        self.assertEqual(result, 3.0)

    def test_frame_12_one_road_open_high_a_penalty(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Test frame: 12 Route = one road, Road = open, Traffic = high, Penalty
        #   = a penalty
        data = sample(incidents=[incident("N1", "R4")])
        # Expected: 3.5
        # Actual: 3.5
        result = score_route(data, ["R4"])
        self.assertEqual(result, 3.5)

    def test_frame_13_several_joined_open_no_data_no_penalty(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Test frame: 13 Route = several joined, Road = open, Traffic = no
        #   data, Penalty = no penalty
        data = sample(incidents=[])
        # Expected: 9.5
        # Actual: 9.5
        result = score_route(data, ["R7", "R6"])
        self.assertEqual(result, 9.5)

    def test_frame_14_several_joined_open_no_data_a_penalty(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Test frame: 14 Route = several joined, Road = open, Traffic = no
        #   data, Penalty = a penalty
        data = sample()
        # Expected: 10.0
        # Actual: 10.0
        result = score_route(data, ["R7", "R6"])
        self.assertEqual(result, 10.0)

    def test_frame_15_several_joined_open_low_no_penalty(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Test frame: 15 Route = several joined, Road = open, Traffic = low,
        #   Penalty = no penalty
        data = sample()
        # Expected: 2.8
        # Actual: 2.8
        result = score_route(data, ["R5", "R2"])
        self.assertEqual(result, 2.8)

    def test_frame_16_several_joined_open_low_a_penalty(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Test frame: 16 Route = several joined, Road = open, Traffic = low,
        #   Penalty = a penalty
        data = sample(incidents=[incident("N1", "R5")])
        # Expected: 3.3
        # Actual: 3.3
        result = score_route(data, ["R5", "R2"])
        self.assertEqual(result, 3.3)

    def test_frame_17_several_joined_open_medium_no_penalty(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Test frame: 17 Route = several joined, Road = open, Traffic = medium,
        #   Penalty = no penalty
        data = sample(incidents=[])
        # Expected: 5.55
        # Actual: 5.55
        result = score_route(data, ["R1", "R3"])
        self.assertEqual(result, 5.55)

    def test_frame_18_several_joined_open_medium_a_penalty(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Test frame: 18 Route = several joined, Road = open, Traffic = medium,
        #   Penalty = a penalty
        data = sample()
        # Expected: 6.55
        # Actual: 6.55
        result = score_route(data, ["R1", "R3"])
        self.assertEqual(result, 6.55)

    def test_frame_19_several_joined_open_high_no_penalty(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Test frame: 19 Route = several joined, Road = open, Traffic = high,
        #   Penalty = no penalty
        data = sample(
            traffic=[record("R1", "high"), record("R2", "high")], incidents=[]
        )
        # Expected: 4.0
        # Actual: 4.0
        result = score_route(data, ["R1", "R2"])
        self.assertEqual(result, 4.0)

    def test_frame_20_several_joined_open_high_a_penalty(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Test frame: 20 Route = several joined, Road = open, Traffic = high,
        #   Penalty = a penalty
        data = sample(traffic=[record("R1", "high"), record("R2", "high")])
        # Expected: 5.0
        # Actual: 5.0
        result = score_route(data, ["R1", "R2"])
        self.assertEqual(result, 5.0)


if __name__ == "__main__":
    unittest.main()

"""Black-box testing, category partition.

Function: traffic_app.incidents.route_penalty
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/route_penalty. TSLgenerator turned it into the 11
test frames in tsl/route_penalty.tsl. Each test below is one of those frames
with real values.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import route_penalty


class RoutePenaltyCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_unknown(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Test frame: 1 <error> Road = unknown
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            route_penalty(data, "R9")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_existing_none_no_resolved(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Test frame: 2 Road = existing, Active incidents = none, Resolved
        #   incidents = no resolved
        data = sample()
        # Expected: 0.0
        # Actual: 0.0
        result = route_penalty(data, "R7")
        self.assertEqual(result, 0.0)

    def test_frame_3_existing_none_a_resolved_high(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Test frame: 3 Road = existing, Active incidents = none, Resolved
        #   incidents = a resolved high
        data = sample(
            incidents=[incident("N1", severity="high", active=False)]
        )
        # Expected: 0.0
        # Actual: 0.0
        result = route_penalty(data, "R1")
        self.assertEqual(result, 0.0)

    def test_frame_4_existing_low_no_resolved(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Test frame: 4 Road = existing, Active incidents = low, Resolved
        #   incidents = no resolved
        data = sample()
        # Expected: 0.5
        # Actual: 0.5
        result = route_penalty(data, "R6")
        self.assertEqual(result, 0.5)

    def test_frame_5_existing_low_a_resolved_high(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Test frame: 5 Road = existing, Active incidents = low, Resolved
        #   incidents = a resolved high
        data = sample(
            incidents=[
                incident("N1"),
                incident("N2", severity="high", active=False),
            ]
        )
        # Expected: 0.5
        # Actual: 0.5
        result = route_penalty(data, "R1")
        self.assertEqual(result, 0.5)

    def test_frame_6_existing_medium_no_resolved(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Test frame: 6 Road = existing, Active incidents = medium, Resolved
        #   incidents = no resolved
        data = sample()
        # Expected: 1.0
        # Actual: 1.0
        result = route_penalty(data, "R1")
        self.assertEqual(result, 1.0)

    def test_frame_7_existing_medium_a_resolved_high(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Test frame: 7 Road = existing, Active incidents = medium, Resolved
        #   incidents = a resolved high
        data = sample(
            incidents=[
                incident("N1", severity="medium"),
                incident("N2", severity="high", active=False),
            ]
        )
        # Expected: 1.0
        # Actual: 1.0
        result = route_penalty(data, "R1")
        self.assertEqual(result, 1.0)

    def test_frame_8_existing_low_and_medium_no_resolved(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Test frame: 8 Road = existing, Active incidents = low and medium,
        #   Resolved incidents = no resolved
        data = sample(
            incidents=[incident("N1"), incident("N2", severity="medium")]
        )
        # Expected: 1.5
        # Actual: 1.5
        result = route_penalty(data, "R1")
        self.assertEqual(result, 1.5)

    def test_frame_9_existing_low_and_medium_a_resolved_high(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Test frame: 9 Road = existing, Active incidents = low and medium,
        #   Resolved incidents = a resolved high
        data = sample(
            incidents=[
                incident("N1"),
                incident("N2", severity="medium"),
                incident("N3", severity="high", active=False),
            ]
        )
        # Expected: 1.5
        # Actual: 1.5
        result = route_penalty(data, "R1")
        self.assertEqual(result, 1.5)

    def test_frame_10_existing_high_no_resolved(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Test frame: 10 Road = existing, Active incidents = high, Resolved
        #   incidents = no resolved
        data = sample()
        # Expected: None
        # Actual: None
        result = route_penalty(data, "R4")
        self.assertIsNone(result)

    def test_frame_11_existing_high_a_resolved_high(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Test frame: 11 Road = existing, Active incidents = high, Resolved
        #   incidents = a resolved high
        data = sample(
            incidents=[
                incident("N1", severity="high"),
                incident("N2", severity="high", active=False),
            ]
        )
        # Expected: None
        # Actual: None
        result = route_penalty(data, "R1")
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()

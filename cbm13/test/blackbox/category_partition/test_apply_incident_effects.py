"""Black-box testing, category partition.

Function: traffic_app.traffic.apply_incident_effects
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/apply_incident_effects. TSLgenerator turned it
into the 10 test frames in tsl/apply_incident_effects.tsl. Each test below is
one of those frames with real values.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.traffic import apply_incident_effects


class ApplyIncidentEffectsCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_unknown(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Test frame: 1 <error> Road = unknown
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            apply_incident_effects(data, "R9")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_past_the_cap(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Test frame: 2 <single> Active incidents = past the cap
        data = sample(
            incidents=[
                incident("N1", "R4"),
                incident("N2", "R4"),
                incident("N3", "R4"),
            ]
        )
        # Expected: {"road_id": "R4", "base": 3, "extra": 3, "score": 5}
        # Actual: {"road_id": "R4", "base": 3, "extra": 3, "score": 5}
        result = apply_incident_effects(data, "R4")
        self.assertEqual(
            result, {"road_id": "R4", "base": 3, "extra": 3, "score": 5}
        )

    def test_frame_3_existing_no_data_none(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Test frame: 3 Road = existing, Latest level = no data, Active
        #   incidents = none
        data = sample()
        # Expected: {"road_id": "R7", "base": 0, "extra": 0, "score": 0}
        # Actual: {"road_id": "R7", "base": 0, "extra": 0, "score": 0}
        result = apply_incident_effects(data, "R7")
        self.assertEqual(
            result, {"road_id": "R7", "base": 0, "extra": 0, "score": 0}
        )

    def test_frame_4_existing_no_data_one(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Test frame: 4 Road = existing, Latest level = no data, Active
        #   incidents = one
        data = sample()
        # Expected: {"road_id": "R6", "base": 0, "extra": 1, "score": 1}
        # Actual: {"road_id": "R6", "base": 0, "extra": 1, "score": 1}
        result = apply_incident_effects(data, "R6")
        self.assertEqual(
            result, {"road_id": "R6", "base": 0, "extra": 1, "score": 1}
        )

    def test_frame_5_existing_low_none(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Test frame: 5 Road = existing, Latest level = low, Active incidents =
        #   none
        data = sample()
        # Expected: {"road_id": "R2", "base": 1, "extra": 0, "score": 1}
        # Actual: {"road_id": "R2", "base": 1, "extra": 0, "score": 1}
        result = apply_incident_effects(data, "R2")
        self.assertEqual(
            result, {"road_id": "R2", "base": 1, "extra": 0, "score": 1}
        )

    def test_frame_6_existing_low_one(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Test frame: 6 Road = existing, Latest level = low, Active incidents =
        #   one
        data = sample(incidents=[incident("N1", "R2")])
        # Expected: {"road_id": "R2", "base": 1, "extra": 1, "score": 2}
        # Actual: {"road_id": "R2", "base": 1, "extra": 1, "score": 2}
        result = apply_incident_effects(data, "R2")
        self.assertEqual(
            result, {"road_id": "R2", "base": 1, "extra": 1, "score": 2}
        )

    def test_frame_7_existing_medium_none(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Test frame: 7 Road = existing, Latest level = medium, Active
        #   incidents = none
        data = sample()
        # Expected: {"road_id": "R3", "base": 2, "extra": 0, "score": 2}
        # Actual: {"road_id": "R3", "base": 2, "extra": 0, "score": 2}
        result = apply_incident_effects(data, "R3")
        self.assertEqual(
            result, {"road_id": "R3", "base": 2, "extra": 0, "score": 2}
        )

    def test_frame_8_existing_medium_one(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Test frame: 8 Road = existing, Latest level = medium, Active
        #   incidents = one
        data = sample()
        # Expected: {"road_id": "R1", "base": 2, "extra": 1, "score": 3}
        # Actual: {"road_id": "R1", "base": 2, "extra": 1, "score": 3}
        result = apply_incident_effects(data, "R1")
        self.assertEqual(
            result, {"road_id": "R1", "base": 2, "extra": 1, "score": 3}
        )

    def test_frame_9_existing_high_none(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Test frame: 9 Road = existing, Latest level = high, Active incidents
        #   = none
        data = sample(incidents=[])
        # Expected: {"road_id": "R4", "base": 3, "extra": 0, "score": 3}
        # Actual: {"road_id": "R4", "base": 3, "extra": 0, "score": 3}
        result = apply_incident_effects(data, "R4")
        self.assertEqual(
            result, {"road_id": "R4", "base": 3, "extra": 0, "score": 3}
        )

    def test_frame_10_existing_high_one(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Test frame: 10 Road = existing, Latest level = high, Active incidents
        #   = one
        data = sample()
        # Expected: {"road_id": "R4", "base": 3, "extra": 1, "score": 4}
        # Actual: {"road_id": "R4", "base": 3, "extra": 1, "score": 4}
        result = apply_incident_effects(data, "R4")
        self.assertEqual(
            result, {"road_id": "R4", "base": 3, "extra": 1, "score": 4}
        )


if __name__ == "__main__":
    unittest.main()

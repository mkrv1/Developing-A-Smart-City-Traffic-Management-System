"""White-box testing, loop testing.

Function: traffic_app.roads.validate_road
Tool: unittest, coverage.py

Loop under test: [A] for key in (start, end), n = 2, and [B] the search for the
ID in the n = 7 roads.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import validate_road


class ValidateRoadLoopTest(unittest.TestCase):

    def test_passes_a_stopped_early(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Passes through the loop: A: 1 pass, start is unknown
        data = sample()
        # Expected: ValueError containing "X does not exist"
        # Actual: ValueError: Intersection X does not exist.
        with self.assertRaisesRegex(ValueError, "X does not exist"):
            validate_road(data, road("R8", "X", "I2"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_passes_a_all(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Passes through the loop: A: n = 2, end is unknown
        data = sample()
        # Expected: ValueError containing "X does not exist"
        # Actual: ValueError: Intersection X does not exist.
        with self.assertRaisesRegex(ValueError, "X does not exist"):
            validate_road(data, road("R8", "I1", "X"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_passes_b_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Passes through the loop: B: 0
        data = sample(roads=[])
        # Expected: True
        # Actual: True
        result = validate_road(data, road("R8"))
        self.assertTrue(result)

    def test_passes_b_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Passes through the loop: B: 1
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Road R1 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            validate_road(data, road("R1"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_passes_b_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Passes through the loop: B: 2
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Road R2 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            validate_road(data, road("R2"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_passes_b_all_but_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Passes through the loop: B: n - 1 = 6
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Road R6 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            validate_road(data, road("R6"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_passes_b_all(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Passes through the loop: B: n = 7
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Road R7 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            validate_road(data, road("R7"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_passes_b_all_no_match(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Passes through the loop: B: n = 7, not found
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_road(data, road("R8"))
        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()

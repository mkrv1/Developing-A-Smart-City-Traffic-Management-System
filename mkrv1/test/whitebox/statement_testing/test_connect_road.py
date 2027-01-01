"""White-box testing, statement testing.

Function: traffic_app.roads.connect_road
Tool: unittest, coverage.py

The function and its helpers (_intersection_exists) have 13 statements.
Together the tests below execute all of them: 13 / 13 = 100% statement
coverage.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import connect_road


class ConnectRoadStatementTest(unittest.TestCase):

    def test_connected(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Statements: 9 new, 9 of 13 covered so far (69%)
        data = sample()
        # Expected: result["start"] is "I4"
        # Actual: result["start"] is "I4"
        result = connect_road(data, "R2", "I4", "I5")
        self.assertEqual(result["start"], "I4")
        self.assertEqual(result["end"], "I5")

    def test_no_road(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Statements: 1 new, 10 of 13 covered so far (76%)
        data = sample()
        # Expected: ValueError containing "Road R8 does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "Road R8 does not exist"):
            connect_road(data, "R8", "I1", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_start(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Statements: 1 new, 11 of 13 covered so far (84%)
        data = sample()
        # Expected: ValueError containing "Intersection X does not exist"
        # Actual: ValueError: Intersection X does not exist.
        with self.assertRaisesRegex(
            ValueError, "Intersection X does not exist"
        ):
            connect_road(data, "R2", "X", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_end(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Statements: 1 new, 12 of 13 covered so far (92%)
        data = sample()
        # Expected: ValueError containing "Intersection Y does not exist"
        # Actual: ValueError: Intersection Y does not exist.
        with self.assertRaisesRegex(
            ValueError, "Intersection Y does not exist"
        ):
            connect_road(data, "R2", "I1", "Y")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_same(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Statements: 1 new, 13 of 13 covered so far (100%)
        data = sample()
        # Expected: ValueError containing "two different"
        # Actual: ValueError: A road must connect two different intersections.
        with self.assertRaisesRegex(ValueError, "two different"):
            connect_road(data, "R2", "I4", "I4")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()

"""Black-box testing, equivalence partitioning.

Function: traffic_app.roads.validate_road
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Road: dict / not dict / field missing.
    ID: new / existing / empty.
    Name: text / empty.
    Distance: number / text / bool / 0 / maximum / over.
    Ends: different / same / unknown.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import validate_road


class ValidateRoadEquivalencePartitioningTest(unittest.TestCase):

    def test_valid(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Class: valid, all valid
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_road(data, road("R8"))
        self.assertTrue(result)

    def test_distance_negative(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Class: invalid, distance negative
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Distance must be greater than 0 and at most 100
        #   km.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            validate_road(data, road("R8", distance=-1))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_distance_text(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Class: invalid, distance is text
        data = sample()
        # Expected: ValueError containing "must be a number"
        # Actual: ValueError: Distance must be a number.
        with self.assertRaisesRegex(ValueError, "must be a number"):
            validate_road(data, road("R8", distance="5"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_distance_bool(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Class: invalid, distance is a bool
        data = sample()
        # Expected: ValueError containing "must be a number"
        # Actual: ValueError: Distance must be a number.
        with self.assertRaisesRegex(ValueError, "must be a number"):
            validate_road(data, road("R8", distance=True))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_not_dict(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Class: invalid, road not a dict
        data = sample()
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Road must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            validate_road(data, ["R8"])
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_fields_missing(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Class: invalid, two fields missing
        data = sample()
        # Expected: ValueError containing "missing: end, distance"
        # Actual: ValueError: Road is missing: end, distance.
        with self.assertRaisesRegex(ValueError, "missing: end, distance"):
            validate_road(data, {"id": "R8", "name": "New", "start": "I1"})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_existing_id(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Class: invalid, ID existing
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Road R1 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            validate_road(data, road("R1"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_unknown_start(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Class: invalid, start unknown
        data = sample()
        # Expected: ValueError containing "I9 does not exist"
        # Actual: ValueError: Intersection I9 does not exist.
        with self.assertRaisesRegex(ValueError, "I9 does not exist"):
            validate_road(data, road("R8", start="I9"))
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()

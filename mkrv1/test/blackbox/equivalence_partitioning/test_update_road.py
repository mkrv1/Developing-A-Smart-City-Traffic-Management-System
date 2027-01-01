"""Black-box testing, equivalence partitioning.

Function: traffic_app.roads.update_road
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Road: existing / unknown.
    Changes: one field / several / empty / not dict.
    Field: allowed / ID / unknown.
    New value: valid / invalid.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import update_road


class UpdateRoadEquivalencePartitioningTest(unittest.TestCase):

    def test_one_field(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Class: valid, one allowed field
        data = sample()
        # Expected: result["name"] is "King Street"
        # Actual: result["name"] is "King Street"
        result = update_road(data, "R1", {"name": "King Street"})
        self.assertEqual(result["name"], "King Street")
        self.assertEqual(result["distance"], 1.2)

    def test_several_fields(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Class: valid, several allowed fields
        data = sample()
        # Expected: result["end"] is "I5"
        # Actual: result["end"] is "I5"
        result = update_road(data, "R1", {"end": "I5", "distance": 7})
        self.assertEqual(result["end"], "I5")
        self.assertEqual(data["roads"][0]["distance"], 7)

    def test_unknown_road(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Class: invalid, road unknown
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            update_road(data, "R9", {"name": "X"})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_empty_changes(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Class: invalid, changes empty
        data = sample()
        # Expected: ValueError containing "non-empty dictionary"
        # Actual: ValueError: Changes must be a non-empty dictionary.
        with self.assertRaisesRegex(ValueError, "non-empty dictionary"):
            update_road(data, "R1", {})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_changes_not_dict(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Class: invalid, changes not a dict
        data = sample()
        # Expected: ValueError containing "non-empty dictionary"
        # Actual: ValueError: Changes must be a non-empty dictionary.
        with self.assertRaisesRegex(ValueError, "non-empty dictionary"):
            update_road(data, "R1", "name")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_change_id(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Class: invalid, field = ID
        data = sample()
        # Expected: ValueError containing "cannot be changed"
        # Actual: ValueError: A road's ID cannot be changed.
        with self.assertRaisesRegex(ValueError, "cannot be changed"):
            update_road(data, "R1", {"id": "R8"})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_unknown_field(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Class: invalid, field unknown
        data = sample()
        # Expected: ValueError containing "Unknown road field: colour"
        # Actual: ValueError: Unknown road field: colour.
        with self.assertRaisesRegex(ValueError, "Unknown road field: colour"):
            update_road(data, "R1", {"colour": "red"})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_invalid_value(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Class: invalid, new value invalid
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Distance must be greater than 0 and at most 100
        #   km.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            update_road(data, "R1", {"distance": -3})
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()

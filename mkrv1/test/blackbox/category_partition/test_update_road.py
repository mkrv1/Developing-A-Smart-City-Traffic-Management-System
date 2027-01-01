"""Black-box testing, category partition.

Function: traffic_app.roads.update_road
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/update_road. TSLgenerator turned it into the 8
test frames in tsl/update_road.tsl. Each test below is one of those frames with
real values.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import update_road


class UpdateRoadCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_unknown_road(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Test frame: 1 <error> Road = unknown road
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            update_road(data, "R9", {"name": "X"})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_empty(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Test frame: 2 <error> Changes = empty
        data = sample()
        # Expected: ValueError containing "non-empty dictionary"
        # Actual: ValueError: Changes must be a non-empty dictionary.
        with self.assertRaisesRegex(ValueError, "non-empty dictionary"):
            update_road(data, "R1", {})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_3_not_a_dict(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Test frame: 3 <error> Changes = not a dict
        data = sample()
        # Expected: ValueError containing "non-empty dictionary"
        # Actual: ValueError: Changes must be a non-empty dictionary.
        with self.assertRaisesRegex(ValueError, "non-empty dictionary"):
            update_road(data, "R1", "name")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_4_the_id(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Test frame: 4 <error> Field = the ID
        data = sample()
        # Expected: ValueError containing "cannot be changed"
        # Actual: ValueError: A road's ID cannot be changed.
        with self.assertRaisesRegex(ValueError, "cannot be changed"):
            update_road(data, "R1", {"id": "R8"})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_5_unknown_field(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Test frame: 5 <error> Field = unknown field
        data = sample()
        # Expected: ValueError containing "Unknown road field: colour"
        # Actual: ValueError: Unknown road field: colour.
        with self.assertRaisesRegex(ValueError, "Unknown road field: colour"):
            update_road(data, "R1", {"colour": "red"})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_6_invalid(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Test frame: 6 <error> New value = invalid
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Distance must be greater than 0 and at most 100
        #   km.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            update_road(data, "R1", {"distance": -3})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_7_existing_one_field_allowed_valid(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Test frame: 7 Road = existing, Changes = one field, Field = allowed,
        #   New value = valid
        data = sample()
        # Expected: result["name"] is "King Street"
        # Actual: result["name"] is "King Street"
        result = update_road(data, "R1", {"name": "King Street"})
        self.assertEqual(result["name"], "King Street")
        self.assertEqual(result["distance"], 1.2)

    def test_frame_8_existing_several_fields_allowed_valid(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Test frame: 8 Road = existing, Changes = several fields, Field =
        #   allowed, New value = valid
        data = sample()
        # Expected: result["end"] is "I5"
        # Actual: result["end"] is "I5"
        result = update_road(data, "R1", {"end": "I5", "distance": 7})
        self.assertEqual(result["end"], "I5")
        self.assertEqual(data["roads"][0]["distance"], 7)


if __name__ == "__main__":
    unittest.main()

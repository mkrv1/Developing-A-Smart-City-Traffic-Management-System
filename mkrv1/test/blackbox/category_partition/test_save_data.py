"""Black-box testing, category partition.

Function: traffic_app.storage.save_data
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/save_data. TSLgenerator turned it into the 8 test
frames in tsl/save_data.tsl. Each test below is one of those frames with real
values.
"""

import unittest

from testing_helpers import sample, save_and_read
from traffic_app.storage import empty_data, save_data


class SaveDataCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_blank(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Test frame: 1 <error> Path = blank
        # Expected: ValueError containing "file path is required"
        # Actual: ValueError: A file path is required.
        with self.assertRaisesRegex(ValueError, "file path is required"):
            save_and_read(sample(), "")

    def test_frame_2_not_text(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Test frame: 2 <error> Path = not text
        # Expected: ValueError containing "file path is required"
        # Actual: ValueError: A file path is required.
        with self.assertRaisesRegex(ValueError, "file path is required"):
            save_data(None, sample())

    def test_frame_3_not_a_dict(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Test frame: 3 <error> Data = not a dict
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Data must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            save_and_read([])

    def test_frame_4_list_missing(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Test frame: 4 <error> Data = list missing
        # Expected: ValueError containing "missing the 'intersections' list"
        # Actual: ValueError: Data is missing the 'intersections' list.
        with self.assertRaisesRegex(
            ValueError, "missing the 'intersections' list"
        ):
            save_and_read({"roads": []})

    def test_frame_5_file_name_only_sample_city(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Test frame: 5 Path = file name only, Data = sample city
        # Expected: sample()
        # Actual: {"intersections": [{"id": "I1", "name": "Station"}, {"id":
        #   "I2", "name": "Market"}, {"id": "I3", "name": "Hospital"}, {"id":
        #   "I4", "name": "School"}, {"id": "I5", "name": "Stadium"}], "roads":
        #   [{"id": "R1", "name": "Station Roa...
        result = save_and_read(sample())
        self.assertEqual(result, sample())

    def test_frame_6_file_name_only_empty_city(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Test frame: 6 Path = file name only, Data = empty city
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = save_and_read(empty_data())
        self.assertEqual(result, empty_data())

    def test_frame_7_with_new_folder_sample_city(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Test frame: 7 Path = with new folder, Data = sample city
        # Expected: sample()
        # Actual: {"intersections": [{"id": "I1", "name": "Station"}, {"id":
        #   "I2", "name": "Market"}, {"id": "I3", "name": "Hospital"}, {"id":
        #   "I4", "name": "School"}, {"id": "I5", "name": "Stadium"}], "roads":
        #   [{"id": "R1", "name": "Station Roa...
        result = save_and_read(sample(), "a/b/data.json")
        self.assertEqual(result, sample())

    def test_frame_8_with_new_folder_empty_city(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Test frame: 8 Path = with new folder, Data = empty city
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = save_and_read(empty_data(), "a/b/data.json")
        self.assertEqual(result, empty_data())


if __name__ == "__main__":
    unittest.main()

"""Black-box testing, category partition.

Function: traffic_app.storage.load_data
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/load_data. TSLgenerator turned it into the 8 test
frames in tsl/load_data.tsl. Each test below is one of those frames with real
values.
"""

import json
import unittest

from testing_helpers import load_text, sample
from traffic_app.storage import empty_data, load_data


class LoadDataCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_blank(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Test frame: 1 <error> Path = blank
        # Expected: ValueError containing "file path is required"
        # Actual: ValueError: A file path is required.
        with self.assertRaisesRegex(ValueError, "file path is required"):
            load_data("")

    def test_frame_2_not_text(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Test frame: 2 <error> Path = not text
        # Expected: ValueError containing "file path is required"
        # Actual: ValueError: A file path is required.
        with self.assertRaisesRegex(ValueError, "file path is required"):
            load_data(None)

    def test_frame_3_missing(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Test frame: 3 <single> File = missing
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = load_data("no_such_file.json")
        self.assertEqual(result, empty_data())

    def test_frame_4_not_json(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Test frame: 4 <error> Content = not JSON
        # Expected: ValueError containing "not valid JSON"
        # Actual: ValueError: <temporary file> is not valid JSON: Expecting
        #   value: line 1 column 1 (char 0)
        with self.assertRaisesRegex(ValueError, "not valid JSON"):
            load_text("hello")

    def test_frame_5_not_an_object(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Test frame: 5 <error> Content = not an object
        # Expected: ValueError containing "must contain a JSON object"
        # Actual: ValueError: <temporary file> must contain a JSON object.
        with self.assertRaisesRegex(ValueError, "must contain a JSON object"):
            load_text("[1, 2]")

    def test_frame_6_value_not_a_list(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Test frame: 6 <error> Content = value not a list
        # Expected: ValueError containing "'traffic' in .* must be a list"
        # Actual: ValueError: 'traffic' in <temporary file> must be a list.
        with self.assertRaisesRegex(
            ValueError, "'traffic' in .* must be a list"
        ):
            load_text('{"traffic": 5}')

    def test_frame_7_text_exists_complete(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Test frame: 7 Path = text, File = exists, Content = complete
        # Expected: sample()
        # Actual: {"intersections": [{"id": "I1", "name": "Station"}, {"id":
        #   "I2", "name": "Market"}, {"id": "I3", "name": "Hospital"}, {"id":
        #   "I4", "name": "School"}, {"id": "I5", "name": "Stadium"}], "roads":
        #   [{"id": "R1", "name": "Station Roa...
        result = load_text(json.dumps(sample()))
        self.assertEqual(result, sample())

    def test_frame_8_text_exists_lists_missing(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Test frame: 8 Path = text, File = exists, Content = lists missing
        # Expected: empty_data()
        # Actual: {"roads": [], "intersections": [], "traffic": [],
        #   "incidents": []}
        result = load_text('{"roads": []}')
        self.assertEqual(result, empty_data())


if __name__ == "__main__":
    unittest.main()

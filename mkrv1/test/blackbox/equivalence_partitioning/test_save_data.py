"""Black-box testing, equivalence partitioning.

Function: traffic_app.storage.save_data
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Path: file name / new folder / empty / not text.
    Data: complete / a list missing / not a dict.
"""

import unittest

from testing_helpers import sample, save_and_read
from traffic_app.storage import save_data


class SaveDataEquivalencePartitioningTest(unittest.TestCase):

    def test_file_name(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Class: valid, file name only, data complete
        # Expected: sample()
        # Actual: {"intersections": [{"id": "I1", "name": "Station"}, {"id":
        #   "I2", "name": "Market"}, {"id": "I3", "name": "Hospital"}, {"id":
        #   "I4", "name": "School"}, {"id": "I5", "name": "Stadium"}], "roads":
        #   [{"id": "R1", "name": "Station Roa...
        result = save_and_read(sample())
        self.assertEqual(result, sample())

    def test_new_folder(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Class: valid, folder does not exist yet
        # Expected: sample()
        # Actual: {"intersections": [{"id": "I1", "name": "Station"}, {"id":
        #   "I2", "name": "Market"}, {"id": "I3", "name": "Hospital"}, {"id":
        #   "I4", "name": "School"}, {"id": "I5", "name": "Stadium"}], "roads":
        #   [{"id": "R1", "name": "Station Roa...
        result = save_and_read(sample(), "a/b/data.json")
        self.assertEqual(result, sample())

    def test_empty_path(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Class: invalid, path empty
        # Expected: ValueError containing "file path is required"
        # Actual: ValueError: A file path is required.
        with self.assertRaisesRegex(ValueError, "file path is required"):
            save_and_read(sample(), "")

    def test_path_not_text(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Class: invalid, path not text
        # Expected: ValueError containing "file path is required"
        # Actual: ValueError: A file path is required.
        with self.assertRaisesRegex(ValueError, "file path is required"):
            save_data(None, sample())

    def test_not_dict(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Class: invalid, data not a dict
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Data must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            save_and_read([])

    def test_list_missing(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Class: invalid, a list missing
        # Expected: ValueError containing "missing the 'intersections' list"
        # Actual: ValueError: Data is missing the 'intersections' list.
        with self.assertRaisesRegex(
            ValueError, "missing the 'intersections' list"
        ):
            save_and_read({"roads": []})


if __name__ == "__main__":
    unittest.main()

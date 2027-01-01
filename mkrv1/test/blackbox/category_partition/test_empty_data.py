"""Black-box testing, category partition.

Function: traffic_app.storage.empty_data
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/empty_data. TSLgenerator turned it into the 2
test frames in tsl/empty_data.tsl. Each test below is one of those frames with
real values.
"""

import unittest

from traffic_app.storage import empty_data


class EmptyDataCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_first(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.storage.empty_data
        # Test frame: 1 Call = first
        # Expected: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = empty_data()
        self.assertEqual(
            result,
            {"intersections": [], "roads": [], "traffic": [], "incidents": []},
        )

    def test_frame_2_repeated(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.storage.empty_data
        # Test frame: 2 Call = repeated
        # Expected: [False, True]
        # Actual: [False, True]
        result = [empty_data() is empty_data(), empty_data() == empty_data()]
        self.assertEqual(result, [False, True])


if __name__ == "__main__":
    unittest.main()

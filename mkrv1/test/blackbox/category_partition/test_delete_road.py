"""Black-box testing, category partition.

Function: traffic_app.roads.delete_road
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/delete_road. TSLgenerator turned it into the 5
test frames in tsl/delete_road.tsl. Each test below is one of those frames with
real values.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import delete_road


class DeleteRoadCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_unknown(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Test frame: 1 <error> Road = unknown
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            delete_road(data, "R9")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_some(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Test frame: 2 <error> Traffic records = some
        data = sample()
        # Expected: ValueError containing "in use by traffic"
        # Actual: ValueError: Road R5 is in use by traffic records.
        with self.assertRaisesRegex(ValueError, "in use by traffic"):
            delete_road(data, "R5")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_3_active(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Test frame: 3 <error> Incidents = active
        data = sample()
        # Expected: ValueError containing "active incident"
        # Actual: ValueError: Road R6 has an active incident.
        with self.assertRaisesRegex(ValueError, "active incident"):
            delete_road(data, "R6")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_4_existing_none_no_incidents(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Test frame: 4 Road = existing, Traffic records = none, Incidents = no
        #   incidents
        data = sample()
        # Expected: result["id"] is "R7"
        # Actual: result["id"] is "R7"
        result = delete_road(data, "R7")
        self.assertEqual(result["id"], "R7")
        self.assertEqual(len(data["roads"]), 6)

    def test_frame_5_existing_none_resolved_only(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Test frame: 5 Road = existing, Traffic records = none, Incidents =
        #   resolved only
        data = sample(traffic=[])
        # Expected: result["id"] is "R2"
        # Actual: result["id"] is "R2"
        result = delete_road(data, "R2")
        self.assertEqual(result["id"], "R2")
        self.assertEqual(len(data["roads"]), 6)


if __name__ == "__main__":
    unittest.main()

"""White-box testing, branch testing.

Function: traffic_app.roads.delete_road
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] the road does not exist
    [2] the road has a traffic record
    [3] the road has an active incident

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F.
"""

import unittest

from testing_helpers import incident, record, road, sample
from traffic_app.roads import delete_road


class DeleteRoadBranchTest(unittest.TestCase):

    def test_incident(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # New branches: 1F, 2F, 3T
        data = sample(incidents=[incident("N1", "R7")])
        # Expected: ValueError containing "active incident"
        # Actual: ValueError: Road R7 has an active incident.
        with self.assertRaisesRegex(ValueError, "active incident"):
            delete_road(data, "R7")
        # Nothing was changed.
        self.assertEqual(data, sample(incidents=[incident("N1", "R7")]))

    def test_no_road(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            delete_road(data, "R8")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_traffic(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # New branches: 2T
        data = sample(traffic=[record("R7")])
        # Expected: ValueError containing "in use by traffic"
        # Actual: ValueError: Road R7 is in use by traffic records.
        with self.assertRaisesRegex(ValueError, "in use by traffic"):
            delete_road(data, "R7")
        # Nothing was changed.
        self.assertEqual(data, sample(traffic=[record("R7")]))

    def test_deleted(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # New branches: 3F
        data = sample(roads=[road("R1")], traffic=[], incidents=[])
        # Expected: result["id"] is "R1"
        # Actual: result["id"] is "R1"
        result = delete_road(data, "R1")
        self.assertEqual(result["id"], "R1")
        self.assertEqual(data["roads"], [])


if __name__ == "__main__":
    unittest.main()

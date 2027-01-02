"""Black-box testing, equivalence partitioning.

Function: traffic_app.roads.delete_road
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Road: existing / unknown.
    Traffic records: none / some.
    Incidents: none / resolved / active.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import delete_road


class DeleteRoadEquivalencePartitioningTest(unittest.TestCase):

    def test_unused(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Class: valid, existing, no traffic, no incidents
        data = sample()
        # Expected: result["id"] is "R7"
        # Actual: result["id"] is "R7"
        result = delete_road(data, "R7")
        self.assertEqual(result["id"], "R7")
        self.assertEqual(len(data["roads"]), 6)

    def test_resolved_incident_only(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Class: valid, no traffic, incident resolved
        data = sample(traffic=[])
        # Expected: result["id"] is "R2"
        # Actual: result["id"] is "R2"
        result = delete_road(data, "R2")
        self.assertEqual(result["id"], "R2")
        self.assertEqual(len(data["roads"]), 6)

    def test_unknown_road(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Class: invalid, road unknown
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            delete_road(data, "R9")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_has_traffic(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Class: invalid, some traffic records
        data = sample()
        # Expected: ValueError containing "in use by traffic"
        # Actual: ValueError: Road R5 is in use by traffic records.
        with self.assertRaisesRegex(ValueError, "in use by traffic"):
            delete_road(data, "R5")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_active_incident(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Class: invalid, no traffic, incident active
        data = sample()
        # Expected: ValueError containing "active incident"
        # Actual: ValueError: Road R6 has an active incident.
        with self.assertRaisesRegex(ValueError, "active incident"):
            delete_road(data, "R6")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()

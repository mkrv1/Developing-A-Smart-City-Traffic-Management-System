"""White-box testing, condition testing.

Function: traffic_app.roads.delete_road
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] road is None
    a=T: test_no_road
    a=F: test_incident

Condition 2:
    [a] any((record["road_id"] == road_id for record in data.get("traffic",
        [])))
    a=T: test_traffic
    a=F: test_incident

Condition 3:
    [a] any((incident["road_id"] == road_id and incident.get("active") for
        incident in data.get("incidents", [])))
    a=T: test_incident
    a=F: test_deleted
"""

import unittest

from testing_helpers import incident, record, road, sample
from traffic_app.roads import delete_road


class DeleteRoadConditionTest(unittest.TestCase):

    def test_incident(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Conditions: 1: a=F; 2: a=F; 3: a=T
        data = sample(incidents=[incident("N1", "R7")])
        # Expected: ValueError containing "active incident"
        # Actual: ValueError: Road R7 has an active incident.
        with self.assertRaisesRegex(ValueError, "active incident"):
            delete_road(data, "R7")
        # Nothing was changed.
        self.assertEqual(data, sample(incidents=[incident("N1", "R7")]))

    def test_no_road(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Conditions: 1: a=T
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            delete_road(data, "R8")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_traffic(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Conditions: 2: a=T
        data = sample(traffic=[record("R7")])
        # Expected: ValueError containing "in use by traffic"
        # Actual: ValueError: Road R7 is in use by traffic records.
        with self.assertRaisesRegex(ValueError, "in use by traffic"):
            delete_road(data, "R7")
        # Nothing was changed.
        self.assertEqual(data, sample(traffic=[record("R7")]))

    def test_deleted(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Conditions: 3: a=F
        data = sample(roads=[road("R1")], traffic=[], incidents=[])
        # Expected: result["id"] is "R1"
        # Actual: result["id"] is "R1"
        result = delete_road(data, "R1")
        self.assertEqual(result["id"], "R1")
        self.assertEqual(data["roads"], [])


if __name__ == "__main__":
    unittest.main()

"""White-box testing, statement testing.

Function: traffic_app.roads.delete_road
Tool: unittest, coverage.py

The function has 9 statements. Together the tests below execute all of them: 9
/ 9 = 100% statement coverage.
"""

import unittest

from testing_helpers import incident, record, road, sample
from traffic_app.roads import delete_road


class DeleteRoadStatementTest(unittest.TestCase):

    def test_deleted(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Statements: 6 new, 6 of 9 covered so far (66%)
        data = sample(roads=[road("R1")], traffic=[], incidents=[])
        # Expected: result["id"] is "R1"
        # Actual: result["id"] is "R1"
        result = delete_road(data, "R1")
        self.assertEqual(result["id"], "R1")
        self.assertEqual(data["roads"], [])

    def test_no_road(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Statements: 1 new, 7 of 9 covered so far (77%)
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            delete_road(data, "R8")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_traffic(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Statements: 1 new, 8 of 9 covered so far (88%)
        data = sample(traffic=[record("R7")])
        # Expected: ValueError containing "in use by traffic"
        # Actual: ValueError: Road R7 is in use by traffic records.
        with self.assertRaisesRegex(ValueError, "in use by traffic"):
            delete_road(data, "R7")
        # Nothing was changed.
        self.assertEqual(data, sample(traffic=[record("R7")]))

    def test_incident(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Statements: 1 new, 9 of 9 covered so far (100%)
        data = sample(incidents=[incident("N1", "R7")])
        # Expected: ValueError containing "active incident"
        # Actual: ValueError: Road R7 has an active incident.
        with self.assertRaisesRegex(ValueError, "active incident"):
            delete_road(data, "R7")
        # Nothing was changed.
        self.assertEqual(data, sample(incidents=[incident("N1", "R7")]))


if __name__ == "__main__":
    unittest.main()

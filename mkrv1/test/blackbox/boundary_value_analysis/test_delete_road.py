"""Black-box testing, boundary value analysis.

Function: traffic_app.roads.delete_road
Tool: unittest, coverage.py

Range: number of traffic records on the road, valid range 0 to 0 (a = b = 0).
"""

import unittest

from testing_helpers import incident, record, sample
from traffic_app.roads import delete_road


class DeleteRoadBoundaryValueAnalysisTest(unittest.TestCase):

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Boundary value: a itself: 0 records
        data = sample(traffic=[], incidents=[])
        # Expected: result["id"] is "R1"
        # Actual: result["id"] is "R1"
        result = delete_road(data, "R1")
        self.assertEqual(result["id"], "R1")
        self.assertEqual(len(data["roads"]), 6)

    def test_just_above_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Boundary value: just above b: 1 record
        data = sample(traffic=[record("R1")], incidents=[])
        # Expected: ValueError containing "in use by traffic"
        # Actual: ValueError: Road R1 is in use by traffic records.
        with self.assertRaisesRegex(ValueError, "in use by traffic"):
            delete_road(data, "R1")
        # Nothing was changed.
        self.assertEqual(data, sample(traffic=[record("R1")], incidents=[]))

    def test_high_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Boundary value: random high value above b: 4 records
        data = sample(traffic=[record("R1")] * 4, incidents=[])
        # Expected: ValueError containing "in use by traffic"
        # Actual: ValueError: Road R1 is in use by traffic records.
        with self.assertRaisesRegex(ValueError, "in use by traffic"):
            delete_road(data, "R1")
        # Nothing was changed.
        self.assertEqual(
            data, sample(traffic=[record("R1")] * 4, incidents=[])
        )

    def test_incidents_just_above(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Boundary value: active incidents just above 0: 1
        data = sample(traffic=[], incidents=[incident("N1")])
        # Expected: ValueError containing "active incident"
        # Actual: ValueError: Road R1 has an active incident.
        with self.assertRaisesRegex(ValueError, "active incident"):
            delete_road(data, "R1")
        # Nothing was changed.
        self.assertEqual(data, sample(traffic=[], incidents=[incident("N1")]))


if __name__ == "__main__":
    unittest.main()

"""White-box testing, loop testing.

Function: traffic_app.roads.delete_road
Tool: unittest, coverage.py

Loop under test: [A] over the n traffic records and [B] over the n incidents.
"""

import unittest

from testing_helpers import incident, record, sample
from traffic_app.roads import delete_road


class DeleteRoadLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Passes through the loop: A: 0, B: 0
        data = sample(traffic=[], incidents=[])
        # Expected: result["id"] is "R1"
        # Actual: result["id"] is "R1"
        result = delete_road(data, "R1")
        self.assertEqual(result["id"], "R1")

    def test_passes_a_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Passes through the loop: A: 1 record, on another road
        data = sample(traffic=[record("R2")], incidents=[])
        # Expected: result["id"] is "R1"
        # Actual: result["id"] is "R1"
        result = delete_road(data, "R1")
        self.assertEqual(result["id"], "R1")

    def test_passes_a_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Passes through the loop: A: 2 records, the second is on this road
        data = sample(traffic=[record("R2"), record("R1")], incidents=[])
        # Expected: ValueError containing "in use by traffic"
        # Actual: ValueError: Road R1 is in use by traffic records.
        with self.assertRaisesRegex(ValueError, "in use by traffic"):
            delete_road(data, "R1")
        # Nothing was changed.
        self.assertEqual(
            data, sample(traffic=[record("R2"), record("R1")], incidents=[])
        )

    def test_passes_a_many(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Passes through the loop: A: n = 6 records
        data = sample(incidents=[])
        # Expected: result["id"] is "R7"
        # Actual: result["id"] is "R7"
        result = delete_road(data, "R7")
        self.assertEqual(result["id"], "R7")

    def test_passes_b_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Passes through the loop: B: 1 incident, on another road
        data = sample(traffic=[], incidents=[incident("N1", "R2")])
        # Expected: result["id"] is "R1"
        # Actual: result["id"] is "R1"
        result = delete_road(data, "R1")
        self.assertEqual(result["id"], "R1")

    def test_passes_b_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Passes through the loop: B: 2 incidents, the second is on this road
        data = sample(
            traffic=[], incidents=[incident("N1", "R2"), incident("N2", "R1")]
        )
        # Expected: ValueError containing "active incident"
        # Actual: ValueError: Road R1 has an active incident.
        with self.assertRaisesRegex(ValueError, "active incident"):
            delete_road(data, "R1")
        # Nothing was changed.
        self.assertEqual(
            data,
            sample(
                traffic=[],
                incidents=[incident("N1", "R2"), incident("N2", "R1")],
            ),
        )

    def test_passes_b_many(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Passes through the loop: B: n = 4 incidents
        data = sample(traffic=[])
        # Expected: result["id"] is "R7"
        # Actual: result["id"] is "R7"
        result = delete_road(data, "R7")
        self.assertEqual(result["id"], "R7")


if __name__ == "__main__":
    unittest.main()

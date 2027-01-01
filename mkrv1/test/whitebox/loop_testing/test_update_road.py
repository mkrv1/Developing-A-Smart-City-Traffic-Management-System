"""White-box testing, loop testing.

Function: traffic_app.roads.update_road
Tool: unittest, coverage.py

Loop under test: [A] over the n changed fields and [B] over the n stored roads.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import update_road


class UpdateRoadLoopTest(unittest.TestCase):

    def test_passes_a_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Passes through the loop: A: 1 field
        data = sample()
        # Expected: result["distance"] is 2
        # Actual: result["distance"] is 2
        result = update_road(data, "R1", {"distance": 2})
        self.assertEqual(result["distance"], 2)

    def test_passes_a_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Passes through the loop: A: 2 fields
        data = sample()
        # Expected: result["name"] is "New"
        # Actual: result["name"] is "New"
        result = update_road(data, "R1", {"distance": 2, "name": "New"})
        self.assertEqual(result["name"], "New")

    def test_passes_a_all(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Passes through the loop: A: n = 4, every field that can change
        data = sample()
        # Expected: {"id": "R1", "name": "New", "start": "I3", "end": "I4",
        #   "distance": 2}
        # Actual: {"id": "R1", "name": "New", "start": "I3", "end": "I4",
        #   "distance": 2}
        result = update_road(
            data,
            "R1",
            {"name": "New", "start": "I3", "end": "I4", "distance": 2},
        )
        self.assertEqual(
            result,
            {
                "id": "R1",
                "name": "New",
                "start": "I3",
                "end": "I4",
                "distance": 2,
            },
        )

    def test_passes_a_unknown(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Passes through the loop: A: n + 1 = 5, one field too many
        data = sample()
        # Expected: ValueError containing "Unknown road field: lanes"
        # Actual: ValueError: Unknown road field: lanes.
        with self.assertRaisesRegex(ValueError, "Unknown road field: lanes"):
            update_road(
                data,
                "R1",
                {
                    "name": "New",
                    "start": "I3",
                    "end": "I4",
                    "distance": 2,
                    "lanes": 2,
                },
            )
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_passes_b_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Passes through the loop: B: 1 road
        data = sample(roads=[road("R1")])
        # Expected: result["distance"] is 2
        # Actual: result["distance"] is 2
        result = update_road(data, "R1", {"distance": 2})
        self.assertEqual(result["distance"], 2)

    def test_passes_b_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Passes through the loop: B: 2 roads
        data = sample(roads=[road("R1"), road("R2")])
        # Expected: result["distance"] is 2
        # Actual: result["distance"] is 2
        result = update_road(data, "R2", {"distance": 2})
        self.assertEqual(result["distance"], 2)


if __name__ == "__main__":
    unittest.main()

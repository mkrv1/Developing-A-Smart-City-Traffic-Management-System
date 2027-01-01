"""White-box testing, branch testing.

Function: traffic_app.roads.add_road
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] validate_road(road) raises

Branches to cover: 1T, 1F.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import add_road


class AddRoadBranchTest(unittest.TestCase):

    def test_invalid_road(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "name must be"
        # Actual: ValueError: Road name must be non-empty text.
        with self.assertRaisesRegex(ValueError, "name must be"):
            add_road(data, "R8", "", "I1", "I2", 1.0)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_road_added(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # New branches: 1F
        data = sample()
        # Expected: result is {"id": "R8", "name": "Canal Street", "start":
        #   "I2", "end": "I5", "distance": 4.0}
        # Actual: result is {"id": "R8", "name": "Canal Street", "start": "I2",
        #   "end": "I5", "distance": 4.0}
        result = add_road(data, "R8", "Canal Street", "I2", "I5", 4.0)
        self.assertEqual(
            result,
            {
                "id": "R8",
                "name": "Canal Street",
                "start": "I2",
                "end": "I5",
                "distance": 4.0,
            },
        )
        self.assertEqual(data["roads"][-1], result)


if __name__ == "__main__":
    unittest.main()

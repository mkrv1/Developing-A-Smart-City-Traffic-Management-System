"""White-box testing, branch testing.

Function: traffic_app.routes.find_routes
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] start is not an intersection
    [2] end is not an intersection
    [3] start == end
    [4] a road joins start and end
    [5] that road is blocked by an incident

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F, 5T, 5F.
"""

import unittest

from testing_helpers import incident, road, sample
from traffic_app.routes import find_routes


class FindRoutesBranchTest(unittest.TestCase):

    def test_blocked(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # New branches: 1F, 2F, 3F, 4T, 5T
        data = sample(
            roads=[road("R1")], incidents=[incident("N1", severity="high")]
        )
        # Expected: []
        # Actual: []
        result = find_routes(data, "I1", "I2")
        self.assertEqual(result, [])

    def test_no_start(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "Unknown intersection: X"
        # Actual: ValueError: Unknown intersection: X.
        with self.assertRaisesRegex(ValueError, "Unknown intersection: X"):
            find_routes(data, "X", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_end(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # New branches: 2T
        data = sample()
        # Expected: ValueError containing "Unknown intersection: Y"
        # Actual: ValueError: Unknown intersection: Y.
        with self.assertRaisesRegex(ValueError, "Unknown intersection: Y"):
            find_routes(data, "I2", "Y")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_same(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # New branches: 3T
        data = sample()
        # Expected: ValueError containing "are the same"
        # Actual: ValueError: Start and end are the same.
        with self.assertRaisesRegex(ValueError, "are the same"):
            find_routes(data, "I2", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_road(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # New branches: 4F
        data = sample(roads=[])
        # Expected: []
        # Actual: []
        result = find_routes(data, "I1", "I2")
        self.assertEqual(result, [])

    def test_found(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # New branches: 5F
        data = sample(roads=[road("R1")], incidents=[])
        # Expected: [["R1"]]
        # Actual: [["R1"]]
        result = find_routes(data, "I1", "I2")
        self.assertEqual(result, [["R1"]])


if __name__ == "__main__":
    unittest.main()

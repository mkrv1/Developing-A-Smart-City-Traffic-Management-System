"""White-box testing, loop testing.

Function: traffic_app.routes.find_routes
Tool: unittest, coverage.py

Loop under test: the nested search in _walk: every step loops over the roads
that leave a place.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import find_routes


class FindRoutesLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Passes through the loop: 0, no road leaves the start
        data = sample(roads=[])
        # Expected: []
        # Actual: []
        result = find_routes(data, "I1", "I2")
        self.assertEqual(result, [])

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Passes through the loop: 1 road leaves the start
        data = sample(roads=[road("R1")], incidents=[])
        # Expected: [["R1"]]
        # Actual: [["R1"]]
        result = find_routes(data, "I1", "I2")
        self.assertEqual(result, [["R1"]])

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Passes through the loop: 2 roads leave the start
        data = sample(roads=[road("R1"), road("R2")], incidents=[])
        # Expected: [["R1"], ["R2"]]
        # Actual: [["R1"], ["R2"]]
        result = find_routes(data, "I1", "I2")
        self.assertEqual(result, [["R1"], ["R2"]])

    def test_passes_inner_loop(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Passes through the loop: 1 road, then 2 roads one level deeper
        data = sample(
            roads=[road("R1"), road("R2", "I2", "I3"), road("R3", "I2", "I3")],
            incidents=[],
        )
        # Expected: [["R1", "R2"], ["R1", "R3"]]
        # Actual: [["R1", "R2"], ["R1", "R3"]]
        result = find_routes(data, "I1", "I3")
        self.assertEqual(result, [["R1", "R2"], ["R1", "R3"]])

    def test_passes_many(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Passes through the loop: several roads on every level
        data = sample()
        # Expected: [["R3"], ["R1", "R2"], ["R7", "R6", "R5", "R2"]]
        # Actual: [["R3"], ["R1", "R2"], ["R7", "R6", "R5", "R2"]]
        result = find_routes(data, "I1", "I3")
        self.assertEqual(
            result, [["R3"], ["R1", "R2"], ["R7", "R6", "R5", "R2"]]
        )


if __name__ == "__main__":
    unittest.main()

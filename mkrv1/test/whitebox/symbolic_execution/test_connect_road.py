"""White-box testing, symbolic execution.

Function: traffic_app.roads.connect_road
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] the road does not exist
    [2] start does not exist
    [3] end does not exist
    [4] start == end

Symbolic execution tree:
    [1]?
      yes:
        => path no_road
      no:
        [2]?
          yes:
            => path no_start
          no:
            [3]?
              yes:
                => path no_end
              no:
                [4]?
                  yes:
                    => path same
                  no:
                    => path connected
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import sample, trace_path
from traffic_app.roads import connect_road


SYMBOLS = {"road_id": "String", "start": "String", "end": "String"}
DOMAIN = ["is_id(road_id)", "is_id(start)", "is_id(end)"]
CONDITIONS = {
    1: "Not(known_road(road_id))",
    2: "Not(known_place(start))",
    3: "Not(known_place(end))",
    4: "start == end",
}
PATHS = {
    "no_road": [1],
    "no_start": [-1, 2],
    "no_end": [-1, -2, 3],
    "same": [-1, -2, -3, 4],
    "connected": [-1, -2, -3, -4],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(road_id, start, end):
    """Build the inputs from the symbols and call the function."""
    data = sample()
    return connect_road(data, road_id, start, end)


class ConnectRoadSymbolicExecutionTest(unittest.TestCase):

    def test_no_road(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Path condition: [1]
        # z3 solution: road_id = "R", start = "0", end = "0"
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(road_id="R", start="0", end="0")

    def test_no_start(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Path condition: NOT [1] AND [2]
        # z3 solution: road_id = "R1", start = "I", end = "0"
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Intersection I does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(road_id="R1", start="I", end="0")

    def test_no_end(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # z3 solution: road_id = "R1", start = "I1", end = "I"
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Intersection I does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(road_id="R1", start="I1", end="I")

    def test_same(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4]
        # z3 solution: road_id = "R1", start = "I1", end = "I1"
        # Expected: ValueError containing "two different"
        # Actual: ValueError: A road must connect two different intersections.
        with self.assertRaisesRegex(ValueError, "two different"):
            run(road_id="R1", start="I1", end="I1")

    def test_connected(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4]
        # z3 solution: road_id = "R1", start = "I2", end = "I1"
        # Expected: [result["id"], result["start"], result["end"]] is ["R1",
        #   "I2", "I1"]
        # Actual: [result["id"], result["start"], result["end"]] is ["R1",
        #   "I2", "I1"]
        result = run(road_id="R1", start="I2", end="I1")
        self.assertEqual(
            [result["id"], result["start"], result["end"]], ["R1", "I2", "I1"]
        )

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Expected: z3 solves all 5 path conditions, the solved inputs take 5
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 5 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(connect_road, lambda: run(**values)))
        self.assertEqual(len(traces), 5)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

"""White-box testing, symbolic execution.

Function: traffic_app.routes.build_road_map
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] there is an intersection
    [2] there is a road
    [3] the road's start or end is not an intersection

Symbolic execution tree:
    [1]?
      yes:
        [2]?
          yes:
            [3]?
              yes:
                => path skipped
              no:
                => path connected
          no:
            => path no_roads
      no:
        [2]?
          yes:
            [3]?
              yes:
                => path roads_only
              no: => infeasible
          no:
            => path empty_city
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import road, sample, trace_path
from traffic_app.routes import build_road_map


SYMBOLS = {"places": "Int", "roads": "Int"}
DOMAIN = ["places >= 0", "places <= 2", "roads >= 0", "roads <= 1"]
CONDITIONS = {
    1: "places >= 1",
    2: "roads == 1",
    3: "places < 2",
}
PATHS = {
    "empty_city": [-1, -2],
    "no_roads": [1, -2],
    "skipped": [1, 2, 3],
    "connected": [1, 2, -3],
    "roads_only": [-1, 2, 3],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(places, roads):
    """Build the inputs from the symbols and call the function."""
    data = sample(
        intersections=[{"id": "I1", "name": "A"}, {"id": "I2", "name": "B"}][
            :places
        ],
        roads=[road("R1", "I1", "I2")][:roads],
    )
    return build_road_map(data)


class BuildRoadMapSymbolicExecutionTest(unittest.TestCase):

    def test_empty_city(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Path condition: NOT [1] AND NOT [2]
        # z3 solution: places = 0, roads = 0
        # Expected: {}
        # Actual: {}
        result = run(places=0, roads=0)
        self.assertEqual(result, {})

    def test_no_roads(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Path condition: [1] AND NOT [2]
        # z3 solution: places = 1, roads = 0
        # Expected: {"I1": []}
        # Actual: {"I1": []}
        result = run(places=1, roads=0)
        self.assertEqual(result, {"I1": []})

    def test_skipped(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Path condition: [1] AND [2] AND [3]
        # z3 solution: places = 1, roads = 1
        # Expected: {"I1": []}
        # Actual: {"I1": []}
        result = run(places=1, roads=1)
        self.assertEqual(result, {"I1": []})

    def test_connected(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Path condition: [1] AND [2] AND NOT [3]
        # z3 solution: places = 2, roads = 1
        # Expected: {"I1": [("I2", "R1")], "I2": [("I1", "R1")]}
        # Actual: {"I1": [("I2", "R1")], "I2": [("I1", "R1")]}
        result = run(places=2, roads=1)
        self.assertEqual(result, {"I1": [("I2", "R1")], "I2": [("I1", "R1")]})

    def test_roads_only(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Path condition: NOT [1] AND [2] AND [3]
        # z3 solution: places = 0, roads = 1
        # Expected: {}
        # Actual: {}
        result = run(places=0, roads=1)
        self.assertEqual(result, {})

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Expected: z3 solves all 5 path conditions, the solved inputs take 5
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 5 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(build_road_map, lambda: run(**values)))
        self.assertEqual(len(traces), 5)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

"""White-box testing, concolic testing.

Function: traffic_app.routes.build_road_map
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] there is an intersection
    [2] there is a road
    [3] the road's start or end is not an intersection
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
SEED = {"places": 0, "roads": 1}


def run(places, roads):
    """Build the inputs from the symbols and call the function."""
    data = sample(
        intersections=[{"id": "I1", "name": "A"}, {"id": "I2", "name": "B"}][
            :places
        ],
        roads=[road("R1", "I1", "I2")][:roads],
    )
    return build_road_map(data)


class BuildRoadMapConcolicTest(unittest.TestCase):

    def test_iteration_1_roads_only(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1] AND [2] AND [3]
        # Expected: {}
        # Actual: {}
        result = run(places=0, roads=1)
        self.assertEqual(result, {})

    def test_iteration_2_empty_city(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # From iteration 1: keep NOT [1], negate [2] and solve
        # Path condition: NOT [1] AND NOT [2]
        # Expected: {}
        # Actual: {}
        result = run(places=0, roads=0)
        self.assertEqual(result, {})

    def test_iteration_3_no_roads(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # From iteration 1: negate [1] and solve
        # Path condition: [1] AND NOT [2]
        # Expected: {"I1": []}
        # Actual: {"I1": []}
        result = run(places=1, roads=0)
        self.assertEqual(result, {"I1": []})

    def test_iteration_4_skipped(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # From iteration 3: keep [1], negate [2] and solve
        # Path condition: [1] AND [2] AND [3]
        # Expected: {"I1": []}
        # Actual: {"I1": []}
        result = run(places=1, roads=1)
        self.assertEqual(result, {"I1": []})

    def test_iteration_5_connected(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # From iteration 4: keep [1] AND [2], negate [3] and solve
        # Path condition: [1] AND [2] AND NOT [3]
        # Expected: {"I1": [("I2", "R1")], "I2": [("I1", "R1")]}
        # Actual: {"I1": [("I2", "R1")], "I2": [("I1", "R1")]}
        result = run(places=2, roads=1)
        self.assertEqual(result, {"I1": [("I2", "R1")], "I2": [("I1", "R1")]})

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Expected: starting from SEED, negating and solving finds all 5 paths,
        #   and each one executes different lines
        # Actual: 5 paths, 5 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(build_road_map, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 5)


if __name__ == "__main__":
    unittest.main()

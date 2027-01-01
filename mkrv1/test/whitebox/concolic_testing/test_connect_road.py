"""White-box testing, concolic testing.

Function: traffic_app.roads.connect_road
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] the road does not exist
    [2] start does not exist
    [3] end does not exist
    [4] start == end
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
SEED = {"road_id": "R1", "start": "I2", "end": "I1"}


def run(road_id, start, end):
    """Build the inputs from the symbols and call the function."""
    data = sample()
    return connect_road(data, road_id, start, end)


class ConnectRoadConcolicTest(unittest.TestCase):

    def test_iteration_1_connected(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4]
        # Expected: [result["id"], result["start"], result["end"]] is ["R1",
        #   "I2", "I1"]
        # Actual: [result["id"], result["start"], result["end"]] is ["R1",
        #   "I2", "I1"]
        result = run(road_id="R1", start="I2", end="I1")
        self.assertEqual(
            [result["id"], result["start"], result["end"]], ["R1", "I2", "I1"]
        )

    def test_iteration_2_same(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # From iteration 1: keep NOT [1] AND NOT [2] AND NOT [3], negate [4]
        #   and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4]
        # Expected: ValueError containing "two different"
        # Actual: ValueError: A road must connect two different intersections.
        with self.assertRaisesRegex(ValueError, "two different"):
            run(road_id="R1", start="I1", end="I1")

    def test_iteration_3_no_end(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # From iteration 1: keep NOT [1] AND NOT [2], negate [3] and solve
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Intersection I does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(road_id="R1", start="I1", end="I")

    def test_iteration_4_no_start(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # From iteration 1: keep NOT [1], negate [2] and solve
        # Path condition: NOT [1] AND [2]
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Intersection I does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(road_id="R1", start="I", end="0")

    def test_iteration_5_no_road(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(road_id="R", start="0", end="0")

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Expected: starting from SEED, negating and solving finds all 5 paths,
        #   and each one executes different lines
        # Actual: 5 paths, 5 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(connect_road, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 5)


if __name__ == "__main__":
    unittest.main()

"""White-box testing, concolic testing.

Function: traffic_app.roads.find_road
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] road_id is not non-empty text
    [2] there is a road 1
    [3] road 1 has this ID
    [4] there is a road 2
    [5] road 2 has this ID
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import road, sample, trace_path
from traffic_app.roads import find_road


SYMBOLS = {"road_id": "String", "roads": "Int"}
DOMAIN = [
    "Or(Length(road_id) == 0, is_id(road_id))",
    "roads >= 0",
    "roads <= 2",
]
CONDITIONS = {
    1: "Length(road_id) == 0",
    2: "roads >= 1",
    3: 'road_id == "R1"',
    4: "roads >= 2",
    5: 'road_id == "R2"',
}
PATHS = {
    "invalid_id": [1],
    "no_roads": [-1, -2],
    "first_matches": [-1, 2, 3],
    "only_road_differs": [-1, 2, -3, -4],
    "second_matches": [-1, 2, -3, 4, 5],
    "none_of_two": [-1, 2, -3, 4, -5],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)
SEED = {"road_id": "R", "roads": 2}


def run(road_id, roads):
    """Build the inputs from the symbols and call the function."""
    data = sample(roads=[road("R1"), road("R2")][:roads])
    return find_road(data, road_id)


class FindRoadConcolicTest(unittest.TestCase):

    def test_iteration_1_none_of_two(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1] AND [2] AND NOT [3] AND [4] AND NOT [5]
        # Expected: None
        # Actual: None
        result = run(road_id="R", roads=2)
        self.assertIsNone(result)

    def test_iteration_2_second_matches(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # From iteration 1: keep NOT [1] AND [2] AND NOT [3] AND [4], negate
        #   [5] and solve
        # Path condition: NOT [1] AND [2] AND NOT [3] AND [4] AND [5]
        # Expected: result["id"] is "R2"
        # Actual: result["id"] is "R2"
        result = run(road_id="R2", roads=2)
        self.assertEqual(result["id"], "R2")

    def test_iteration_3_only_road_differs(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # From iteration 1: keep NOT [1] AND [2] AND NOT [3], negate [4] and
        #   solve
        # Path condition: NOT [1] AND [2] AND NOT [3] AND NOT [4]
        # Expected: None
        # Actual: None
        result = run(road_id="R", roads=1)
        self.assertIsNone(result)

    def test_iteration_4_first_matches(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # From iteration 1: keep NOT [1] AND [2], negate [3] and solve
        # Path condition: NOT [1] AND [2] AND [3]
        # Expected: result["id"] is "R1"
        # Actual: result["id"] is "R1"
        result = run(road_id="R1", roads=1)
        self.assertEqual(result["id"], "R1")

    def test_iteration_5_no_roads(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # From iteration 1: keep NOT [1], negate [2] and solve
        # Path condition: NOT [1] AND NOT [2]
        # Expected: None
        # Actual: None
        result = run(road_id="0", roads=0)
        self.assertIsNone(result)

    def test_iteration_6_invalid_id(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Road ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            run(road_id="", roads=0)

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Expected: starting from SEED, negating and solving finds all 6 paths,
        #   and each one executes different lines
        # Actual: 6 paths, 6 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(find_road, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 6)


if __name__ == "__main__":
    unittest.main()

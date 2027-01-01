"""White-box testing, symbolic execution.

Function: traffic_app.roads.find_road
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] road_id is not non-empty text
    [2] there is a road 1
    [3] road 1 has this ID
    [4] there is a road 2
    [5] road 2 has this ID

Symbolic execution tree:
    [1]?
      yes:
        => path invalid_id
      no:
        [2]?
          yes:
            [3]?
              yes:
                => path first_matches
              no:
                [4]?
                  yes:
                    [5]?
                      yes:
                        => path second_matches
                      no:
                        => path none_of_two
                  no:
                    => path only_road_differs
          no:
            => path no_roads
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


def run(road_id, roads):
    """Build the inputs from the symbols and call the function."""
    data = sample(roads=[road("R1"), road("R2")][:roads])
    return find_road(data, road_id)


class FindRoadSymbolicExecutionTest(unittest.TestCase):

    def test_invalid_id(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Path condition: [1]
        # z3 solution: road_id = "", roads = 0
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Road ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            run(road_id="", roads=0)

    def test_no_roads(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Path condition: NOT [1] AND NOT [2]
        # z3 solution: road_id = "0", roads = 0
        # Expected: None
        # Actual: None
        result = run(road_id="0", roads=0)
        self.assertIsNone(result)

    def test_first_matches(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Path condition: NOT [1] AND [2] AND [3]
        # z3 solution: road_id = "R1", roads = 1
        # Expected: result["id"] is "R1"
        # Actual: result["id"] is "R1"
        result = run(road_id="R1", roads=1)
        self.assertEqual(result["id"], "R1")

    def test_only_road_differs(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Path condition: NOT [1] AND [2] AND NOT [3] AND NOT [4]
        # z3 solution: road_id = "R", roads = 1
        # Expected: None
        # Actual: None
        result = run(road_id="R", roads=1)
        self.assertIsNone(result)

    def test_second_matches(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Path condition: NOT [1] AND [2] AND NOT [3] AND [4] AND [5]
        # z3 solution: road_id = "R2", roads = 2
        # Expected: result["id"] is "R2"
        # Actual: result["id"] is "R2"
        result = run(road_id="R2", roads=2)
        self.assertEqual(result["id"], "R2")

    def test_none_of_two(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Path condition: NOT [1] AND [2] AND NOT [3] AND [4] AND NOT [5]
        # z3 solution: road_id = "R", roads = 2
        # Expected: None
        # Actual: None
        result = run(road_id="R", roads=2)
        self.assertIsNone(result)

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Expected: z3 solves all 6 path conditions, the solved inputs take 6
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 6 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(find_road, lambda: run(**values)))
        self.assertEqual(len(traces), 6)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

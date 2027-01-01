"""White-box testing, symbolic execution.

Function: traffic_app.traffic.find_roads_without_traffic
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] there is a road
    [2] the road has no record

Symbolic execution tree:
    [1]?
      yes:
        [2]?
          yes:
            => path without_record
          no:
            => path with_record
      no:
        => path no_roads
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import record, road, sample, trace_path
from traffic_app.traffic import find_roads_without_traffic


SYMBOLS = {"roads": "Int", "has_record": "Bool"}
DOMAIN = ["roads >= 0", "roads <= 1"]
CONDITIONS = {
    1: "roads == 1",
    2: "Not(has_record)",
}
PATHS = {
    "no_roads": [-1],
    "without_record": [1, 2],
    "with_record": [1, -2],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(roads, has_record):
    """Build the inputs from the symbols and call the function."""
    data = sample(
        roads=[road("R1")][:roads],
        traffic=[record("R1")] if has_record else [],
    )
    return find_roads_without_traffic(data)


class FindRoadsWithoutTrafficSymbolicExecutionTest(unittest.TestCase):

    def test_no_roads(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Path condition: NOT [1]
        # z3 solution: roads = 0, has_record = False
        # Expected: []
        # Actual: []
        result = run(roads=0, has_record=False)
        self.assertEqual(result, [])

    def test_without_record(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Path condition: [1] AND [2]
        # z3 solution: roads = 1, has_record = False
        # Expected: ["R1"]
        # Actual: ["R1"]
        result = run(roads=1, has_record=False)
        self.assertEqual(result, ["R1"])

    def test_with_record(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Path condition: [1] AND NOT [2]
        # z3 solution: roads = 1, has_record = True
        # Expected: []
        # Actual: []
        result = run(roads=1, has_record=True)
        self.assertEqual(result, [])

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Expected: z3 solves all 3 path conditions, the solved inputs take 3
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 3 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(
                trace_path(find_roads_without_traffic, lambda: run(**values))
            )
        self.assertEqual(len(traces), 3)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

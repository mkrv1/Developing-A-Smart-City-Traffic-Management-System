"""White-box testing, symbolic execution.

Function: traffic_app.traffic.rank_congested_roads
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] limit is given
    [2] limit is not a whole number
    [3] limit <= 0

Symbolic execution tree:
    [1]?
      yes:
        [2]?
          yes:
            => path not_whole
          no:
            [3]?
              yes:
                => path too_small
              no:
                => path limited
      no:
        => path no_limit
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import record, road, sample, trace_path
from traffic_app.traffic import rank_congested_roads


SYMBOLS = {"limit_given": "Bool", "is_whole": "Bool", "limit": "Int"}
DOMAIN = ["limit >= -9", "limit <= 9"]
CONDITIONS = {
    1: "limit_given",
    2: "Not(is_whole)",
    3: "limit <= 0",
}
PATHS = {
    "no_limit": [-1],
    "not_whole": [1, 2],
    "too_small": [1, -2, 3],
    "limited": [1, -2, -3],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(limit_given, is_whole, limit):
    """Build the inputs from the symbols and call the function."""
    data = sample(
        roads=[road("R1"), road("R2")], traffic=[record("R2")], incidents=[]
    )
    if not limit_given:
        return rank_congested_roads(data)
    return rank_congested_roads(data, limit if is_whole else "3")


class RankCongestedRoadsSymbolicExecutionTest(unittest.TestCase):

    def test_no_limit(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Path condition: NOT [1]
        # z3 solution: limit_given = False, is_whole = False, limit = -9
        # Expected: [item["road_id"] for item in result] is ["R2", "R1"]
        # Actual: [item["road_id"] for item in result] is ["R2", "R1"]
        result = run(limit_given=False, is_whole=False, limit=-9)
        self.assertEqual([item["road_id"] for item in result], ["R2", "R1"])

    def test_not_whole(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Path condition: [1] AND [2]
        # z3 solution: limit_given = True, is_whole = False, limit = -9
        # Expected: ValueError containing "whole number"
        # Actual: ValueError: Limit must be a whole number.
        with self.assertRaisesRegex(ValueError, "whole number"):
            run(limit_given=True, is_whole=False, limit=-9)

    def test_too_small(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Path condition: [1] AND NOT [2] AND [3]
        # z3 solution: limit_given = True, is_whole = True, limit = -9
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Limit must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            run(limit_given=True, is_whole=True, limit=-9)

    def test_limited(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Path condition: [1] AND NOT [2] AND NOT [3]
        # z3 solution: limit_given = True, is_whole = True, limit = 1
        # Expected: [item["road_id"] for item in result] is ["R2"]
        # Actual: [item["road_id"] for item in result] is ["R2"]
        result = run(limit_given=True, is_whole=True, limit=1)
        self.assertEqual([item["road_id"] for item in result], ["R2"])

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Expected: z3 solves all 4 path conditions, the solved inputs take 4
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 4 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(rank_congested_roads, lambda: run(**values)))
        self.assertEqual(len(traces), 4)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

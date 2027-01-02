"""White-box testing, concolic testing.

Function: traffic_app.traffic.rank_congested_roads
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] limit is given
    [2] limit is not a whole number
    [3] limit <= 0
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
SEED = {"limit_given": True, "is_whole": True, "limit": 1}


def run(limit_given, is_whole, limit):
    """Build the inputs from the symbols and call the function."""
    data = sample(
        roads=[road("R1"), road("R2")], traffic=[record("R2")], incidents=[]
    )
    if not limit_given:
        return rank_congested_roads(data)
    return rank_congested_roads(data, limit if is_whole else "3")


class RankCongestedRoadsConcolicTest(unittest.TestCase):

    def test_iteration_1_limited(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Seed input: the concrete input that starts the search
        # Path condition: [1] AND NOT [2] AND NOT [3]
        # Expected: [item["road_id"] for item in result] is ["R2"]
        # Actual: [item["road_id"] for item in result] is ["R2"]
        result = run(limit_given=True, is_whole=True, limit=1)
        self.assertEqual([item["road_id"] for item in result], ["R2"])

    def test_iteration_2_too_small(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # From iteration 1: keep [1] AND NOT [2], negate [3] and solve
        # Path condition: [1] AND NOT [2] AND [3]
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Limit must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            run(limit_given=True, is_whole=True, limit=-9)

    def test_iteration_3_not_whole(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # From iteration 1: keep [1], negate [2] and solve
        # Path condition: [1] AND [2]
        # Expected: ValueError containing "whole number"
        # Actual: ValueError: Limit must be a whole number.
        with self.assertRaisesRegex(ValueError, "whole number"):
            run(limit_given=True, is_whole=False, limit=-9)

    def test_iteration_4_no_limit(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # From iteration 1: negate [1] and solve
        # Path condition: NOT [1]
        # Expected: [item["road_id"] for item in result] is ["R2", "R1"]
        # Actual: [item["road_id"] for item in result] is ["R2", "R1"]
        result = run(limit_given=False, is_whole=False, limit=-9)
        self.assertEqual([item["road_id"] for item in result], ["R2", "R1"])

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Expected: starting from SEED, negating and solving finds all 4 paths,
        #   and each one executes different lines
        # Actual: 4 paths, 4 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(rank_congested_roads, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 4)


if __name__ == "__main__":
    unittest.main()

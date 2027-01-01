"""White-box testing, concolic testing.

Function: traffic_app.roads.list_roads
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    none
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import road, sample, trace_path
from traffic_app.roads import list_roads


SYMBOLS = {"first": "Int", "second": "Int"}
DOMAIN = [
    "first >= 1",
    "first <= 9",
    "second >= 1",
    "second <= 9",
    "first != second",
]
CONDITIONS = {}
PATHS = {
    "only_path": [],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)
SEED = {"first": 1, "second": 2}


def run(first, second):
    """Build the inputs from the symbols and call the function."""
    data = sample(roads=[road(f"R{first}"), road(f"R{second}")])
    return list_roads(data)


class ListRoadsConcolicTest(unittest.TestCase):

    def test_iteration_1_only_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.list_roads
        # Seed input: the concrete input that starts the search
        # Path condition: true (there are no conditions)
        # Expected: IDs ["R1", "R2"]
        # Actual: IDs ["R1", "R2"]
        result = run(first=1, second=2)
        self.assertEqual([item["id"] for item in result], ["R1", "R2"])

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.list_roads
        # Expected: starting from SEED, negating and solving finds all 1 paths,
        #   and each one executes different lines
        # Actual: 1 paths, 1 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(list_roads, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 1)


if __name__ == "__main__":
    unittest.main()

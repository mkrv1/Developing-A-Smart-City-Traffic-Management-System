"""White-box testing, concolic testing.

Function: traffic_app.traffic.find_roads_without_traffic
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] there is a road
    [2] the road has no record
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
SEED = {"roads": 1, "has_record": True}


def run(roads, has_record):
    """Build the inputs from the symbols and call the function."""
    data = sample(
        roads=[road("R1")][:roads],
        traffic=[record("R1")] if has_record else [],
    )
    return find_roads_without_traffic(data)


class FindRoadsWithoutTrafficConcolicTest(unittest.TestCase):

    def test_iteration_1_with_record(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Seed input: the concrete input that starts the search
        # Path condition: [1] AND NOT [2]
        # Expected: []
        # Actual: []
        result = run(roads=1, has_record=True)
        self.assertEqual(result, [])

    def test_iteration_2_without_record(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # From iteration 1: keep [1], negate [2] and solve
        # Path condition: [1] AND [2]
        # Expected: ["R1"]
        # Actual: ["R1"]
        result = run(roads=1, has_record=False)
        self.assertEqual(result, ["R1"])

    def test_iteration_3_no_roads(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # From iteration 1: negate [1] and solve
        # Path condition: NOT [1]
        # Expected: []
        # Actual: []
        result = run(roads=0, has_record=False)
        self.assertEqual(result, [])

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Expected: starting from SEED, negating and solving finds all 3 paths,
        #   and each one executes different lines
        # Actual: 3 paths, 3 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(find_roads_without_traffic, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 3)


if __name__ == "__main__":
    unittest.main()

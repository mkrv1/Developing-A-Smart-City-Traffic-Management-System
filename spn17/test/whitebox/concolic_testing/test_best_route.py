"""White-box testing, concolic testing.

Function: traffic_app.routes.best_route
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] start or end is invalid
    [2] there is no route
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import road, sample, trace_path
from traffic_app.routes import best_route


SYMBOLS = {"start": "String", "end": "String", "has_road": "Bool"}
DOMAIN = ["is_id(start)", "is_id(end)", "start != end"]
CONDITIONS = {
    1: "Or(Not(known_place(start)), Not(known_place(end)))",
    2: "Not(has_road)",
}
PATHS = {
    "invalid": [1],
    "no_route": [-1, 2],
    "found": [-1, -2],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)
SEED = {"start": "I3", "end": "I1", "has_road": True}


def run(start, end, has_road):
    """Build the inputs from the symbols and call the function."""
    data = sample(
        roads=[road("R1", start, end)] if has_road else [],
        traffic=[],
        incidents=[],
    )
    return best_route(data, start, end)


class BestRouteConcolicTest(unittest.TestCase):

    def test_iteration_1_found(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1] AND NOT [2]
        # Expected: {"roads": ["R1"], "score": 1.0}
        # Actual: {"roads": ["R1"], "score": 1.0}
        result = run(start="I3", end="I1", has_road=True)
        self.assertEqual(result, {"roads": ["R1"], "score": 1.0})

    def test_iteration_2_no_route(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # From iteration 1: keep NOT [1], negate [2] and solve
        # Path condition: NOT [1] AND [2]
        # Expected: None
        # Actual: None
        result = run(start="I3", end="I1", has_road=False)
        self.assertIsNone(result)

    def test_iteration_3_invalid(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
        # Expected: ValueError containing "Unknown intersection"
        # Actual: ValueError: Unknown intersection: I.
        with self.assertRaisesRegex(ValueError, "Unknown intersection"):
            run(start="I", end="0", has_road=False)

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Expected: starting from SEED, negating and solving finds all 3 paths,
        #   and each one executes different lines
        # Actual: 3 paths, 3 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(best_route, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 3)


if __name__ == "__main__":
    unittest.main()

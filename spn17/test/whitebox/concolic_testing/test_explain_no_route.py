"""White-box testing, concolic testing.

Function: traffic_app.routes.explain_no_route
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] start is not an intersection
    [2] end is not an intersection
    [3] start == end
    [4] there is no route even without incidents
    [5] there is no route with incidents
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import incident, road, sample, trace_path
from traffic_app.routes import explain_no_route


SYMBOLS = {
    "start": "String",
    "end": "String",
    "has_road": "Bool",
    "is_blocked": "Bool",
}
DOMAIN = ["is_id(start)", "is_id(end)"]
CONDITIONS = {
    1: "Not(known_place(start))",
    2: "Not(known_place(end))",
    3: "start == end",
    4: "Not(has_road)",
    5: "is_blocked",
}
PATHS = {
    "no_start": [1],
    "no_end": [-1, 2],
    "same": [-1, -2, 3],
    "no_roads": [-1, -2, -3, 4],
    "blocked": [-1, -2, -3, -4, 5],
    "open": [-1, -2, -3, -4, -5],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)
SEED = {"start": "I2", "end": "I1", "has_road": True, "is_blocked": False}


def run(start, end, has_road, is_blocked):
    """Build the inputs from the symbols and call the function."""
    data = sample(
        roads=[road("R1", start, end)] if has_road else [],
        incidents=[incident("N1", severity="high")] if is_blocked else [],
    )
    return explain_no_route(data, start, end)


class ExplainNoRouteConcolicTest(unittest.TestCase):

    def test_iteration_1_open(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [5]
        # Expected: "A route is available."
        # Actual: "A route is available."
        result = run(start="I2", end="I1", has_road=True, is_blocked=False)
        self.assertEqual(result, "A route is available.")

    def test_iteration_2_blocked(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # From iteration 1: keep NOT [1] AND NOT [2] AND NOT [3] AND NOT [4],
        #   negate [5] and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND [5]
        # Expected: "All routes are blocked by incidents."
        # Actual: "All routes are blocked by incidents."
        result = run(start="I2", end="I1", has_road=True, is_blocked=True)
        self.assertEqual(result, "All routes are blocked by incidents.")

    def test_iteration_3_no_roads(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # From iteration 1: keep NOT [1] AND NOT [2] AND NOT [3], negate [4]
        #   and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4]
        # Expected: "No roads connect I2 and I1."
        # Actual: "No roads connect I2 and I1."
        result = run(start="I2", end="I1", has_road=False, is_blocked=False)
        self.assertEqual(result, "No roads connect I2 and I1.")

    def test_iteration_4_same(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # From iteration 1: keep NOT [1] AND NOT [2], negate [3] and solve
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # Expected: "Start and end are the same."
        # Actual: "Start and end are the same."
        result = run(start="I1", end="I1", has_road=False, is_blocked=False)
        self.assertEqual(result, "Start and end are the same.")

    def test_iteration_5_no_end(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # From iteration 1: keep NOT [1], negate [2] and solve
        # Path condition: NOT [1] AND [2]
        # Expected: "Unknown intersection: I."
        # Actual: "Unknown intersection: I."
        result = run(start="I1", end="I", has_road=False, is_blocked=False)
        self.assertEqual(result, "Unknown intersection: I.")

    def test_iteration_6_no_start(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
        # Expected: "Unknown intersection: I."
        # Actual: "Unknown intersection: I."
        result = run(start="I", end="0", has_road=False, is_blocked=False)
        self.assertEqual(result, "Unknown intersection: I.")

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Expected: starting from SEED, negating and solving finds all 6 paths,
        #   and each one executes different lines
        # Actual: 6 paths, 6 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(explain_no_route, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 6)


if __name__ == "__main__":
    unittest.main()

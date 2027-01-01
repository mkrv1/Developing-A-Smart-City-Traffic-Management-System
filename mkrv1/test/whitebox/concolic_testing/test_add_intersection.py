"""White-box testing, concolic testing.

Function: traffic_app.roads.add_intersection
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] intersection_id is not non-empty text
    [2] name is not non-empty text
    [3] the ID already exists
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import sample, trace_path
from traffic_app.roads import add_intersection


SYMBOLS = {"intersection_id": "String", "name": "String"}
DOMAIN = [
    "Or(Length(intersection_id) == 0, is_id(intersection_id))",
    "Or(Length(name) == 0, is_word(name))",
]
CONDITIONS = {
    1: "Length(intersection_id) == 0",
    2: "Length(name) == 0",
    3: "known_place(intersection_id)",
}
PATHS = {
    "invalid_id": [1],
    "invalid_name": [-1, 2],
    "duplicate": [-1, -2, 3],
    "added": [-1, -2, -3],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)
SEED = {"intersection_id": "I", "name": "a"}


def run(intersection_id, name):
    """Build the inputs from the symbols and call the function."""
    data = sample()
    return add_intersection(data, intersection_id, name)


class AddIntersectionConcolicTest(unittest.TestCase):

    def test_iteration_1_added(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1] AND NOT [2] AND NOT [3]
        # Expected: {"id": "I", "name": "a"}
        # Actual: {"id": "I", "name": "a"}
        result = run(intersection_id="I", name="a")
        self.assertEqual(result, {"id": "I", "name": "a"})

    def test_iteration_2_duplicate(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # From iteration 1: keep NOT [1] AND NOT [2], negate [3] and solve
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Intersection I1 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            run(intersection_id="I1", name="a")

    def test_iteration_3_invalid_name(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # From iteration 1: keep NOT [1], negate [2] and solve
        # Path condition: NOT [1] AND [2]
        # Expected: ValueError containing "name must be"
        # Actual: ValueError: Intersection name must be non-empty text.
        with self.assertRaisesRegex(ValueError, "name must be"):
            run(intersection_id="0", name="")

    def test_iteration_4_invalid_id(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
        # Expected: ValueError containing "ID must be"
        # Actual: ValueError: Intersection ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "ID must be"):
            run(intersection_id="", name="")

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Expected: starting from SEED, negating and solving finds all 4 paths,
        #   and each one executes different lines
        # Actual: 4 paths, 4 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(add_intersection, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 4)


if __name__ == "__main__":
    unittest.main()

"""White-box testing, concolic testing.

Function: traffic_app.incidents.resolve_incident
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] the incident does not exist
    [2] the incident is already resolved
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import incident, sample, trace_path
from traffic_app.incidents import resolve_incident


SYMBOLS = {"exists": "Bool", "is_active": "Bool"}
DOMAIN = []
CONDITIONS = {
    1: "Not(exists)",
    2: "Not(is_active)",
}
PATHS = {
    "missing": [1],
    "resolved_before": [-1, 2],
    "resolved_now": [-1, -2],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)
SEED = {"exists": True, "is_active": True}


def run(exists, is_active):
    """Build the inputs from the symbols and call the function."""
    data = sample(
        incidents=[incident("N1", active=is_active)] if exists else []
    )
    return resolve_incident(data, "N1")


class ResolveIncidentConcolicTest(unittest.TestCase):

    def test_iteration_1_resolved_now(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1] AND NOT [2]
        # Expected: result["active"] is False
        # Actual: result["active"] is False
        result = run(exists=True, is_active=True)
        self.assertFalse(result["active"])

    def test_iteration_2_resolved_before(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # From iteration 1: keep NOT [1], negate [2] and solve
        # Path condition: NOT [1] AND [2]
        # Expected: ValueError containing "already resolved"
        # Actual: ValueError: Incident N1 is already resolved.
        with self.assertRaisesRegex(ValueError, "already resolved"):
            run(exists=True, is_active=False)

    def test_iteration_3_missing(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Incident N1 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(exists=False, is_active=False)

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Expected: starting from SEED, negating and solving finds all 3 paths,
        #   and each one executes different lines
        # Actual: 3 paths, 3 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(resolve_incident, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 3)


if __name__ == "__main__":
    unittest.main()

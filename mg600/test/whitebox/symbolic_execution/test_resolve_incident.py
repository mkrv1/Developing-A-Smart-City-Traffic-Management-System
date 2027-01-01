"""White-box testing, symbolic execution.

Function: traffic_app.incidents.resolve_incident
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] the incident does not exist
    [2] the incident is already resolved

Symbolic execution tree:
    [1]?
      yes:
        => path missing
      no:
        [2]?
          yes:
            => path resolved_before
          no:
            => path resolved_now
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


def run(exists, is_active):
    """Build the inputs from the symbols and call the function."""
    data = sample(
        incidents=[incident("N1", active=is_active)] if exists else []
    )
    return resolve_incident(data, "N1")


class ResolveIncidentSymbolicExecutionTest(unittest.TestCase):

    def test_missing(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Path condition: [1]
        # z3 solution: exists = False, is_active = False
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Incident N1 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(exists=False, is_active=False)

    def test_resolved_before(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Path condition: NOT [1] AND [2]
        # z3 solution: exists = True, is_active = False
        # Expected: ValueError containing "already resolved"
        # Actual: ValueError: Incident N1 is already resolved.
        with self.assertRaisesRegex(ValueError, "already resolved"):
            run(exists=True, is_active=False)

    def test_resolved_now(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Path condition: NOT [1] AND NOT [2]
        # z3 solution: exists = True, is_active = True
        # Expected: result["active"] is False
        # Actual: result["active"] is False
        result = run(exists=True, is_active=True)
        self.assertFalse(result["active"])

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Expected: z3 solves all 3 path conditions, the solved inputs take 3
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 3 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(resolve_incident, lambda: run(**values)))
        self.assertEqual(len(traces), 3)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

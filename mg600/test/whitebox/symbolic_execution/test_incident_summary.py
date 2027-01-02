"""White-box testing, symbolic execution.

Function: traffic_app.incidents.incident_summary
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] there is an incident
    [2] the incident is active

Symbolic execution tree:
    [1]?
      yes:
        [2]?
          yes:
            => path active
          no:
            => path resolved
      no:
        => path no_incidents
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import incident, sample, trace_path
from traffic_app.incidents import incident_summary


SYMBOLS = {"incidents": "Int", "is_active": "Bool"}
DOMAIN = ["incidents >= 0", "incidents <= 1"]
CONDITIONS = {
    1: "incidents == 1",
    2: "is_active",
}
PATHS = {
    "no_incidents": [-1],
    "active": [1, 2],
    "resolved": [1, -2],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(incidents, is_active):
    """Build the inputs from the symbols and call the function."""
    data = sample(
        incidents=[incident("N1", "R3", "high", is_active)][:incidents]
    )
    return incident_summary(data)


class IncidentSummarySymbolicExecutionTest(unittest.TestCase):

    def test_no_incidents(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Path condition: NOT [1]
        # z3 solution: incidents = 0, is_active = False
        # Expected: result["total"] is 0
        # Actual: result["total"] is 0
        result = run(incidents=0, is_active=False)
        self.assertEqual(result["total"], 0)

    def test_active(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Path condition: [1] AND [2]
        # z3 solution: incidents = 1, is_active = True
        # Expected: result["active_by_severity"]["high"] is 1
        # Actual: result["active_by_severity"]["high"] is 1
        result = run(incidents=1, is_active=True)
        self.assertEqual(result["active_by_severity"]["high"], 1)
        self.assertEqual(result["roads_affected"], ["R3"])

    def test_resolved(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Path condition: [1] AND NOT [2]
        # z3 solution: incidents = 1, is_active = False
        # Expected: result["resolved"] is 1
        # Actual: result["resolved"] is 1
        result = run(incidents=1, is_active=False)
        self.assertEqual(result["resolved"], 1)
        self.assertEqual(result["active"], 0)

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Expected: z3 solves all 3 path conditions, the solved inputs take 3
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 3 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(incident_summary, lambda: run(**values)))
        self.assertEqual(len(traces), 3)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

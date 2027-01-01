"""White-box testing, symbolic execution.

Function: traffic_app.incidents.list_active_incidents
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
            => path not_active
      no:
        => path no_incidents
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import incident, sample, trace_path
from traffic_app.incidents import list_active_incidents


SYMBOLS = {"incidents": "Int", "is_active": "Bool"}
DOMAIN = ["incidents >= 0", "incidents <= 1"]
CONDITIONS = {
    1: "incidents == 1",
    2: "is_active",
}
PATHS = {
    "no_incidents": [-1],
    "active": [1, 2],
    "not_active": [1, -2],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(incidents, is_active):
    """Build the inputs from the symbols and call the function."""
    data = sample(incidents=[incident("N1", active=is_active)][:incidents])
    return list_active_incidents(data)


class ListActiveIncidentsSymbolicExecutionTest(unittest.TestCase):

    def test_no_incidents(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # Path condition: NOT [1]
        # z3 solution: incidents = 0, is_active = False
        # Expected: []
        # Actual: []
        result = run(incidents=0, is_active=False)
        self.assertEqual(result, [])

    def test_active(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # Path condition: [1] AND [2]
        # z3 solution: incidents = 1, is_active = True
        # Expected: IDs ["N1"]
        # Actual: IDs ["N1"]
        result = run(incidents=1, is_active=True)
        self.assertEqual([item["id"] for item in result], ["N1"])

    def test_not_active(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # Path condition: [1] AND NOT [2]
        # z3 solution: incidents = 1, is_active = False
        # Expected: []
        # Actual: []
        result = run(incidents=1, is_active=False)
        self.assertEqual(result, [])

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # Expected: z3 solves all 3 path conditions, the solved inputs take 3
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 3 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(
                trace_path(list_active_incidents, lambda: run(**values))
            )
        self.assertEqual(len(traces), 3)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

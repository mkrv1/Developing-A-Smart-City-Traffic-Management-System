"""White-box testing, symbolic execution.

Function: traffic_app.incidents.list_incidents
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    none

Symbolic execution tree:
    => path only_path
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import incident, sample, trace_path
from traffic_app.incidents import list_incidents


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


def run(first, second):
    """Build the inputs from the symbols and call the function."""
    data = sample(incidents=[incident(f"N{first}"), incident(f"N{second}")])
    return list_incidents(data)


class ListIncidentsSymbolicExecutionTest(unittest.TestCase):

    def test_only_path(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.list_incidents
        # Path condition: true (there are no conditions)
        # z3 solution: first = 1, second = 2
        # Expected: IDs ["N1", "N2"]
        # Actual: IDs ["N1", "N2"]
        result = run(first=1, second=2)
        self.assertEqual([item["id"] for item in result], ["N1", "N2"])

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.list_incidents
        # Expected: z3 solves all 1 path conditions, the solved inputs take 1
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 1 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(list_incidents, lambda: run(**values)))
        self.assertEqual(len(traces), 1)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

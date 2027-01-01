"""White-box testing, symbolic execution.

Function: traffic_app.incidents.report_incident
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] validate_incident(incident) raises

Symbolic execution tree:
    [1]?
      yes:
        => path invalid
      no:
        => path reported
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import sample, trace_path
from traffic_app.incidents import report_incident


SYMBOLS = {"incident_id": "String"}
DOMAIN = [
    "Or(Length(incident_id) == 0, is_id(incident_id))",
    "Not(known_incident(incident_id))",
]
CONDITIONS = {
    1: "Length(incident_id) == 0",
}
PATHS = {
    "invalid": [1],
    "reported": [-1],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(incident_id):
    """Build the inputs from the symbols and call the function."""
    data = sample()
    return report_incident(data, incident_id, "R1", "Fallen tree", "low")


class ReportIncidentSymbolicExecutionTest(unittest.TestCase):

    def test_invalid(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Path condition: [1]
        # z3 solution: incident_id = ""
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Incident ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            run(incident_id="")

    def test_reported(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Path condition: NOT [1]
        # z3 solution: incident_id = "N"
        # Expected: {"id": "N", "road_id": "R1", "description": "Fallen tree",
        #   "severity": "low", "active": True}
        # Actual: {"id": "N", "road_id": "R1", "description": "Fallen tree",
        #   "severity": "low", "active": True}
        result = run(incident_id="N")
        self.assertEqual(
            result,
            {
                "id": "N",
                "road_id": "R1",
                "description": "Fallen tree",
                "severity": "low",
                "active": True,
            },
        )

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Expected: z3 solves all 2 path conditions, the solved inputs take 2
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 2 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(report_incident, lambda: run(**values)))
        self.assertEqual(len(traces), 2)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

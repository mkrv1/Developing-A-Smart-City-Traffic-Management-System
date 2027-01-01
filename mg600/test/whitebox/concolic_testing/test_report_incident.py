"""White-box testing, concolic testing.

Function: traffic_app.incidents.report_incident
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] validate_incident(incident) raises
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
SEED = {"incident_id": "N"}


def run(incident_id):
    """Build the inputs from the symbols and call the function."""
    data = sample()
    return report_incident(data, incident_id, "R1", "Fallen tree", "low")


class ReportIncidentConcolicTest(unittest.TestCase):

    def test_iteration_1_reported(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1]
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

    def test_iteration_2_invalid(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Incident ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            run(incident_id="")

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Expected: starting from SEED, negating and solving finds all 2 paths,
        #   and each one executes different lines
        # Actual: 2 paths, 2 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(report_incident, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 2)


if __name__ == "__main__":
    unittest.main()

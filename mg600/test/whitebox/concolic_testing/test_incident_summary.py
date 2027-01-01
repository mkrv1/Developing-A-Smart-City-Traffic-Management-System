"""White-box testing, concolic testing.

Function: traffic_app.incidents.incident_summary
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] there is an incident
    [2] the incident is active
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
SEED = {"incidents": 1, "is_active": False}


def run(incidents, is_active):
    """Build the inputs from the symbols and call the function."""
    data = sample(
        incidents=[incident("N1", "R3", "high", is_active)][:incidents]
    )
    return incident_summary(data)


class IncidentSummaryConcolicTest(unittest.TestCase):

    def test_iteration_1_resolved(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Seed input: the concrete input that starts the search
        # Path condition: [1] AND NOT [2]
        # Expected: result["resolved"] is 1
        # Actual: result["resolved"] is 1
        result = run(incidents=1, is_active=False)
        self.assertEqual(result["resolved"], 1)
        self.assertEqual(result["active"], 0)

    def test_iteration_2_active(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # From iteration 1: keep [1], negate [2] and solve
        # Path condition: [1] AND [2]
        # Expected: result["active_by_severity"]["high"] is 1
        # Actual: result["active_by_severity"]["high"] is 1
        result = run(incidents=1, is_active=True)
        self.assertEqual(result["active_by_severity"]["high"], 1)
        self.assertEqual(result["roads_affected"], ["R3"])

    def test_iteration_3_no_incidents(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # From iteration 1: negate [1] and solve
        # Path condition: NOT [1]
        # Expected: result["total"] is 0
        # Actual: result["total"] is 0
        result = run(incidents=0, is_active=False)
        self.assertEqual(result["total"], 0)

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Expected: starting from SEED, negating and solving finds all 3 paths,
        #   and each one executes different lines
        # Actual: 3 paths, 3 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(incident_summary, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 3)


if __name__ == "__main__":
    unittest.main()

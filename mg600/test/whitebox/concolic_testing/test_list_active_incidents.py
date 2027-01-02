"""White-box testing, concolic testing.

Function: traffic_app.incidents.list_active_incidents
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
SEED = {"incidents": 1, "is_active": False}


def run(incidents, is_active):
    """Build the inputs from the symbols and call the function."""
    data = sample(incidents=[incident("N1", active=is_active)][:incidents])
    return list_active_incidents(data)


class ListActiveIncidentsConcolicTest(unittest.TestCase):

    def test_iteration_1_not_active(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # Seed input: the concrete input that starts the search
        # Path condition: [1] AND NOT [2]
        # Expected: []
        # Actual: []
        result = run(incidents=1, is_active=False)
        self.assertEqual(result, [])

    def test_iteration_2_active(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # From iteration 1: keep [1], negate [2] and solve
        # Path condition: [1] AND [2]
        # Expected: IDs ["N1"]
        # Actual: IDs ["N1"]
        result = run(incidents=1, is_active=True)
        self.assertEqual([item["id"] for item in result], ["N1"])

    def test_iteration_3_no_incidents(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # From iteration 1: negate [1] and solve
        # Path condition: NOT [1]
        # Expected: []
        # Actual: []
        result = run(incidents=0, is_active=False)
        self.assertEqual(result, [])

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # Expected: starting from SEED, negating and solving finds all 3 paths,
        #   and each one executes different lines
        # Actual: 3 paths, 3 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(list_active_incidents, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 3)


if __name__ == "__main__":
    unittest.main()

"""White-box testing, concolic testing.

Function: traffic_app.incidents.filter_incidents
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] severity is given and invalid
    [2] there is an incident
    [3] road_id is given and the incident is on another road
    [4] severity is given and the incident has another severity
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import incident, sample, trace_path
from traffic_app.incidents import filter_incidents


SYMBOLS = {
    "severity_given": "Bool",
    "severity": "String",
    "incidents": "Int",
    "road_given": "Bool",
    "road_id": "String",
}
DOMAIN = [
    "is_word(severity)",
    "incidents >= 0",
    "incidents <= 1",
    "is_id(road_id)",
]
CONDITIONS = {
    1: 'And(severity_given, Not(one_of(severity, "low", "medium", "high")))',
    2: "incidents == 1",
    3: 'And(road_given, road_id != "R1")',
    4: 'And(severity_given, severity != "low")',
}
PATHS = {
    "bad_severity": [1],
    "no_incidents": [-1, -2],
    "other_road": [-1, 2, 3],
    "other_severity": [-1, 2, -3, 4],
    "kept": [-1, 2, -3, -4],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)
SEED = {
    "severity_given": False,
    "severity": "a",
    "incidents": 1,
    "road_given": False,
    "road_id": "0",
}


def run(severity_given, severity, incidents, road_given, road_id):
    """Build the inputs from the symbols and call the function."""
    data = sample(incidents=[incident("N1", "R1", "low")][:incidents])
    return filter_incidents(
        data,
        road_id if road_given else None,
        severity if severity_given else None,
    )


class FilterIncidentsConcolicTest(unittest.TestCase):

    def test_iteration_1_kept(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1] AND [2] AND NOT [3] AND NOT [4]
        # Expected: IDs ["N1"]
        # Actual: IDs ["N1"]
        result = run(
            severity_given=False,
            severity="a",
            incidents=1,
            road_given=False,
            road_id="0",
        )
        self.assertEqual([item["id"] for item in result], ["N1"])

    def test_iteration_2_other_severity(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # From iteration 1: keep NOT [1] AND [2] AND NOT [3], negate [4] and
        #   solve
        # Path condition: NOT [1] AND [2] AND NOT [3] AND [4]
        # Expected: []
        # Actual: []
        result = run(
            severity_given=True,
            severity="medium",
            incidents=1,
            road_given=False,
            road_id="0",
        )
        self.assertEqual(result, [])

    def test_iteration_3_other_road(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # From iteration 1: keep NOT [1] AND [2], negate [3] and solve
        # Path condition: NOT [1] AND [2] AND [3]
        # Expected: []
        # Actual: []
        result = run(
            severity_given=False,
            severity="a",
            incidents=1,
            road_given=True,
            road_id="R",
        )
        self.assertEqual(result, [])

    def test_iteration_4_no_incidents(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # From iteration 1: keep NOT [1], negate [2] and solve
        # Path condition: NOT [1] AND NOT [2]
        # Expected: []
        # Actual: []
        result = run(
            severity_given=False,
            severity="a",
            incidents=0,
            road_given=False,
            road_id="0",
        )
        self.assertEqual(result, [])

    def test_iteration_5_bad_severity(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Severity must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            run(
                severity_given=True,
                severity="m",
                incidents=0,
                road_given=False,
                road_id="0",
            )

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Expected: starting from SEED, negating and solving finds all 5 paths,
        #   and each one executes different lines
        # Actual: 5 paths, 5 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(filter_incidents, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 5)


if __name__ == "__main__":
    unittest.main()

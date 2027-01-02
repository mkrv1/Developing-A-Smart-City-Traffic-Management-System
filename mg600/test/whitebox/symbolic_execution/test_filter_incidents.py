"""White-box testing, symbolic execution.

Function: traffic_app.incidents.filter_incidents
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] severity is given and invalid
    [2] there is an incident
    [3] road_id is given and the incident is on another road
    [4] severity is given and the incident has another severity

Symbolic execution tree:
    [1]?
      yes:
        => path bad_severity
      no:
        [2]?
          yes:
            [3]?
              yes:
                => path other_road
              no:
                [4]?
                  yes:
                    => path other_severity
                  no:
                    => path kept
          no:
            => path no_incidents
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


def run(severity_given, severity, incidents, road_given, road_id):
    """Build the inputs from the symbols and call the function."""
    data = sample(incidents=[incident("N1", "R1", "low")][:incidents])
    return filter_incidents(
        data,
        road_id if road_given else None,
        severity if severity_given else None,
    )


class FilterIncidentsSymbolicExecutionTest(unittest.TestCase):

    def test_bad_severity(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Path condition: [1]
        # z3 solution: severity_given = True, severity = "m", incidents = 0,
        #   road_given = False, road_id = "0"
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

    def test_no_incidents(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Path condition: NOT [1] AND NOT [2]
        # z3 solution: severity_given = False, severity = "a", incidents = 0,
        #   road_given = False, road_id = "0"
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

    def test_other_road(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Path condition: NOT [1] AND [2] AND [3]
        # z3 solution: severity_given = False, severity = "a", incidents = 1,
        #   road_given = True, road_id = "R"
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

    def test_other_severity(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Path condition: NOT [1] AND [2] AND NOT [3] AND [4]
        # z3 solution: severity_given = True, severity = "high", incidents = 1,
        #   road_given = False, road_id = "0"
        # Expected: []
        # Actual: []
        result = run(
            severity_given=True,
            severity="high",
            incidents=1,
            road_given=False,
            road_id="0",
        )
        self.assertEqual(result, [])

    def test_kept(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Path condition: NOT [1] AND [2] AND NOT [3] AND NOT [4]
        # z3 solution: severity_given = False, severity = "a", incidents = 1,
        #   road_given = False, road_id = "0"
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

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Expected: z3 solves all 5 path conditions, the solved inputs take 5
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 5 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(filter_incidents, lambda: run(**values)))
        self.assertEqual(len(traces), 5)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

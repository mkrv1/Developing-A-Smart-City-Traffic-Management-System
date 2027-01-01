"""White-box testing, symbolic execution.

Function: traffic_app.incidents.route_penalty
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] the road does not exist
    [2] there is an active incident
    [3] the incident is on another road
    [4] the incident is high

Symbolic execution tree:
    [1]?
      yes:
        => path no_road
      no:
        [2]?
          yes:
            [3]?
              yes:
                => path other_road
              no:
                [4]?
                  yes:
                    => path blocked
                  no:
                    => path penalty
          no:
            => path no_incident
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import incident, sample, trace_path
from traffic_app.incidents import route_penalty


SYMBOLS = {
    "road_id": "String",
    "is_active": "Bool",
    "same_road": "Bool",
    "severity": "String",
}
DOMAIN = ["is_id(road_id)", 'one_of(severity, "low", "medium", "high")']
CONDITIONS = {
    1: "Not(known_road(road_id))",
    2: "is_active",
    3: "Not(same_road)",
    4: 'severity == "high"',
}
PATHS = {
    "no_road": [1],
    "no_incident": [-1, -2],
    "other_road": [-1, 2, 3],
    "blocked": [-1, 2, -3, 4],
    "penalty": [-1, 2, -3, -4],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(road_id, is_active, same_road, severity):
    """Build the inputs from the symbols and call the function."""
    stored = incident(
        "N1", road_id if same_road else "other", severity, is_active
    )
    data = sample(incidents=[stored])
    return route_penalty(data, road_id)


class RoutePenaltySymbolicExecutionTest(unittest.TestCase):

    def test_no_road(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Path condition: [1]
        # z3 solution: road_id = "R", is_active = False, same_road = False,
        #   severity = "high"
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(road_id="R", is_active=False, same_road=False, severity="high")

    def test_no_incident(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Path condition: NOT [1] AND NOT [2]
        # z3 solution: road_id = "R1", is_active = False, same_road = False,
        #   severity = "high"
        # Expected: 0.0
        # Actual: 0.0
        result = run(
            road_id="R1", is_active=False, same_road=False, severity="high"
        )
        self.assertEqual(result, 0.0)

    def test_other_road(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Path condition: NOT [1] AND [2] AND [3]
        # z3 solution: road_id = "R1", is_active = True, same_road = False,
        #   severity = "high"
        # Expected: 0.0
        # Actual: 0.0
        result = run(
            road_id="R1", is_active=True, same_road=False, severity="high"
        )
        self.assertEqual(result, 0.0)

    def test_blocked(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Path condition: NOT [1] AND [2] AND NOT [3] AND [4]
        # z3 solution: road_id = "R1", is_active = True, same_road = True,
        #   severity = "high"
        # Expected: None
        # Actual: None
        result = run(
            road_id="R1", is_active=True, same_road=True, severity="high"
        )
        self.assertIsNone(result)

    def test_penalty(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Path condition: NOT [1] AND [2] AND NOT [3] AND NOT [4]
        # z3 solution: road_id = "R1", is_active = True, same_road = True,
        #   severity = "medium"
        # Expected: 1.0
        # Actual: 1.0
        result = run(
            road_id="R1", is_active=True, same_road=True, severity="medium"
        )
        self.assertEqual(result, 1.0)

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Expected: z3 solves all 5 path conditions, the solved inputs take 5
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 5 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(route_penalty, lambda: run(**values)))
        self.assertEqual(len(traces), 5)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

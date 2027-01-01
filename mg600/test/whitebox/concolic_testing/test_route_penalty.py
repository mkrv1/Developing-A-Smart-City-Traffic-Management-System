"""White-box testing, concolic testing.

Function: traffic_app.incidents.route_penalty
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] the road does not exist
    [2] there is an active incident
    [3] the incident is on another road
    [4] the incident is high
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
SEED = {
    "road_id": "R1",
    "is_active": True,
    "same_road": True,
    "severity": "medium",
}


def run(road_id, is_active, same_road, severity):
    """Build the inputs from the symbols and call the function."""
    stored = incident(
        "N1", road_id if same_road else "other", severity, is_active
    )
    data = sample(incidents=[stored])
    return route_penalty(data, road_id)


class RoutePenaltyConcolicTest(unittest.TestCase):

    def test_iteration_1_penalty(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1] AND [2] AND NOT [3] AND NOT [4]
        # Expected: 1.0
        # Actual: 1.0
        result = run(
            road_id="R1", is_active=True, same_road=True, severity="medium"
        )
        self.assertEqual(result, 1.0)

    def test_iteration_2_blocked(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # From iteration 1: keep NOT [1] AND [2] AND NOT [3], negate [4] and
        #   solve
        # Path condition: NOT [1] AND [2] AND NOT [3] AND [4]
        # Expected: None
        # Actual: None
        result = run(
            road_id="R1", is_active=True, same_road=True, severity="high"
        )
        self.assertIsNone(result)

    def test_iteration_3_other_road(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # From iteration 1: keep NOT [1] AND [2], negate [3] and solve
        # Path condition: NOT [1] AND [2] AND [3]
        # Expected: 0.0
        # Actual: 0.0
        result = run(
            road_id="R1", is_active=True, same_road=False, severity="low"
        )
        self.assertEqual(result, 0.0)

    def test_iteration_4_no_incident(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # From iteration 1: keep NOT [1], negate [2] and solve
        # Path condition: NOT [1] AND NOT [2]
        # Expected: 0.0
        # Actual: 0.0
        result = run(
            road_id="R1", is_active=False, same_road=False, severity="low"
        )
        self.assertEqual(result, 0.0)

    def test_iteration_5_no_road(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(road_id="R", is_active=False, same_road=False, severity="high")

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Expected: starting from SEED, negating and solving finds all 5 paths,
        #   and each one executes different lines
        # Actual: 5 paths, 5 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(route_penalty, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 5)


if __name__ == "__main__":
    unittest.main()

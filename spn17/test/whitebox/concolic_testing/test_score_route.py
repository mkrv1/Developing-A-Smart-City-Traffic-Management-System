"""White-box testing, concolic testing.

Function: traffic_app.routes.score_route
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] road_ids is empty
    [2] road 1 does not exist
    [3] road 1 is blocked
    [4] road 1 has no traffic data
    [5] there is a road 2
    [6] road 2 does not exist
    [7] roads 1 and 2 do not share an intersection
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import incident, record, road, sample, trace_path
from traffic_app.routes import score_route


SYMBOLS = {
    "roads": "Int",
    "first_known": "Bool",
    "first_blocked": "Bool",
    "first_has_data": "Bool",
    "second_known": "Bool",
    "joined": "Bool",
}
DOMAIN = ["roads >= 0", "roads <= 2"]
CONDITIONS = {
    1: "roads == 0",
    2: "Not(first_known)",
    3: "first_blocked",
    4: "Not(first_has_data)",
    5: "roads == 2",
    6: "Not(second_known)",
    7: "Not(joined)",
}
PATHS = {
    "empty": [1],
    "no_road": [-1, 2],
    "blocked": [-1, -2, 3],
    "no_data": [-1, -2, -3, 4, -5],
    "with_data": [-1, -2, -3, -4, -5],
    "second_missing": [-1, -2, -3, -4, 5, 6],
    "not_joined": [-1, -2, -3, -4, 5, -6, 7],
    "two_roads": [-1, -2, -3, -4, 5, -6, -7],
    "no_data_second_missing": [-1, -2, -3, 4, 5, 6],
    "no_data_not_joined": [-1, -2, -3, 4, 5, -6, 7],
    "no_data_two_roads": [-1, -2, -3, 4, 5, -6, -7],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)
SEED = {
    "roads": 2,
    "first_known": True,
    "first_blocked": False,
    "first_has_data": False,
    "second_known": True,
    "joined": True,
}


def run(
    roads, first_known, first_blocked, first_has_data, second_known, joined
):
    """Build the inputs from the symbols and call the function."""
    second = (
        road("R2", "I2", "I3", 2.0) if joined else road("R2", "I4", "I5", 2.0)
    )
    data = sample(
        roads=[road("R1")] * first_known + [second] * second_known,
        traffic=[record("R1", "medium")] if first_has_data else [],
        incidents=[incident("N1", severity="high")] if first_blocked else [],
    )
    return score_route(data, ["R1", "R2"][:roads])


class ScoreRouteConcolicTest(unittest.TestCase):

    def test_iteration_1_no_data_two_roads(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND [5] AND
        #   NOT [6] AND NOT [7]
        # Expected: 3.0
        # Actual: 3.0
        result = run(
            roads=2,
            first_known=True,
            first_blocked=False,
            first_has_data=False,
            second_known=True,
            joined=True,
        )
        self.assertEqual(result, 3.0)

    def test_iteration_2_no_data_not_joined(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # From iteration 1: keep NOT [1] AND NOT [2] AND NOT [3] AND [4] AND
        #   [5] AND NOT [6], negate [7] and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND [5] AND
        #   NOT [6] AND [7]
        # Expected: ValueError containing "do not connect"
        # Actual: ValueError: Roads R1 and R2 do not connect.
        with self.assertRaisesRegex(ValueError, "do not connect"):
            run(
                roads=2,
                first_known=True,
                first_blocked=False,
                first_has_data=False,
                second_known=True,
                joined=False,
            )

    def test_iteration_3_no_data_second_missing(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # From iteration 1: keep NOT [1] AND NOT [2] AND NOT [3] AND [4] AND
        #   [5], negate [6] and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND [5] AND
        #   [6]
        # Expected: ValueError containing "R2 does not exist"
        # Actual: ValueError: Road R2 does not exist.
        with self.assertRaisesRegex(ValueError, "R2 does not exist"):
            run(
                roads=2,
                first_known=True,
                first_blocked=False,
                first_has_data=False,
                second_known=False,
                joined=False,
            )

    def test_iteration_4_no_data(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # From iteration 1: keep NOT [1] AND NOT [2] AND NOT [3] AND [4],
        #   negate [5] and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5]
        # Expected: 1.0
        # Actual: 1.0
        result = run(
            roads=1,
            first_known=True,
            first_blocked=False,
            first_has_data=False,
            second_known=False,
            joined=False,
        )
        self.assertEqual(result, 1.0)

    def test_iteration_5_with_data(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # From iteration 1: keep NOT [1] AND NOT [2] AND NOT [3], negate [4]
        #   and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [5]
        # Expected: 1.5
        # Actual: 1.5
        result = run(
            roads=1,
            first_known=True,
            first_blocked=False,
            first_has_data=True,
            second_known=False,
            joined=False,
        )
        self.assertEqual(result, 1.5)

    def test_iteration_6_blocked(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # From iteration 1: keep NOT [1] AND NOT [2], negate [3] and solve
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # Expected: ValueError containing "blocked by an incident"
        # Actual: ValueError: Road R1 is blocked by an incident.
        with self.assertRaisesRegex(ValueError, "blocked by an incident"):
            run(
                roads=1,
                first_known=True,
                first_blocked=True,
                first_has_data=False,
                second_known=False,
                joined=False,
            )

    def test_iteration_7_no_road(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # From iteration 1: keep NOT [1], negate [2] and solve
        # Path condition: NOT [1] AND [2]
        # Expected: ValueError containing "R1 does not exist"
        # Actual: ValueError: Road R1 does not exist.
        with self.assertRaisesRegex(ValueError, "R1 does not exist"):
            run(
                roads=1,
                first_known=False,
                first_blocked=False,
                first_has_data=False,
                second_known=False,
                joined=False,
            )

    def test_iteration_8_empty(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
        # Expected: ValueError containing "at least one road"
        # Actual: ValueError: A route needs at least one road.
        with self.assertRaisesRegex(ValueError, "at least one road"):
            run(
                roads=0,
                first_known=False,
                first_blocked=False,
                first_has_data=False,
                second_known=False,
                joined=False,
            )

    def test_iteration_9_second_missing(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # From iteration 5: keep NOT [1] AND NOT [2] AND NOT [3] AND NOT [4],
        #   negate [5] and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND [5]
        #   AND [6]
        # Expected: ValueError containing "R2 does not exist"
        # Actual: ValueError: Road R2 does not exist.
        with self.assertRaisesRegex(ValueError, "R2 does not exist"):
            run(
                roads=2,
                first_known=True,
                first_blocked=False,
                first_has_data=True,
                second_known=False,
                joined=False,
            )

    def test_iteration_10_not_joined(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # From iteration 9: keep NOT [1] AND NOT [2] AND NOT [3] AND NOT [4]
        #   AND [5], negate [6] and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND [5]
        #   AND NOT [6] AND [7]
        # Expected: ValueError containing "do not connect"
        # Actual: ValueError: Roads R1 and R2 do not connect.
        with self.assertRaisesRegex(ValueError, "do not connect"):
            run(
                roads=2,
                first_known=True,
                first_blocked=False,
                first_has_data=True,
                second_known=True,
                joined=False,
            )

    def test_iteration_11_two_roads(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # From iteration 10: keep NOT [1] AND NOT [2] AND NOT [3] AND NOT [4]
        #   AND [5] AND NOT [6], negate [7] and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND [5]
        #   AND NOT [6] AND NOT [7]
        # Expected: 3.5
        # Actual: 3.5
        result = run(
            roads=2,
            first_known=True,
            first_blocked=False,
            first_has_data=True,
            second_known=True,
            joined=True,
        )
        self.assertEqual(result, 3.5)

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Expected: starting from SEED, negating and solving finds all 11
        #   paths, and each one executes different lines
        # Actual: 11 paths, 11 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(score_route, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 11)


if __name__ == "__main__":
    unittest.main()

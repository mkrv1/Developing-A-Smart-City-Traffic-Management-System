"""White-box testing, symbolic execution.

Function: traffic_app.routes.score_route
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] road_ids is empty
    [2] road 1 does not exist
    [3] road 1 is blocked
    [4] road 1 has no traffic data
    [5] there is a road 2
    [6] road 2 does not exist
    [7] roads 1 and 2 do not share an intersection

Symbolic execution tree:
    [1]?
      yes:
        => path empty
      no:
        [2]?
          yes:
            => path no_road
          no:
            [3]?
              yes:
                => path blocked
              no:
                [4]?
                  yes:
                    [5]?
                      yes:
                        [6]?
                          yes:
                            => path no_data_second_missing
                          no:
                            [7]?
                              yes:
                                => path no_data_not_joined
                              no:
                                => path no_data_two_roads
                      no:
                        => path no_data
                  no:
                    [5]?
                      yes:
                        [6]?
                          yes:
                            => path second_missing
                          no:
                            [7]?
                              yes:
                                => path not_joined
                              no:
                                => path two_roads
                      no:
                        => path with_data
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


class ScoreRouteSymbolicExecutionTest(unittest.TestCase):

    def test_empty(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Path condition: [1]
        # z3 solution: roads = 0, first_known = False, first_blocked = False,
        #   first_has_data = False, second_known = False, joined = False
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

    def test_no_road(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Path condition: NOT [1] AND [2]
        # z3 solution: roads = 1, first_known = False, first_blocked = False,
        #   first_has_data = False, second_known = False, joined = False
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

    def test_blocked(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # z3 solution: roads = 1, first_known = True, first_blocked = True,
        #   first_has_data = False, second_known = False, joined = False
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

    def test_no_data(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5]
        # z3 solution: roads = 1, first_known = True, first_blocked = False,
        #   first_has_data = False, second_known = False, joined = False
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

    def test_with_data(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [5]
        # z3 solution: roads = 1, first_known = True, first_blocked = False,
        #   first_has_data = True, second_known = False, joined = False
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

    def test_second_missing(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND [5]
        #   AND [6]
        # z3 solution: roads = 2, first_known = True, first_blocked = False,
        #   first_has_data = True, second_known = False, joined = False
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

    def test_not_joined(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND [5]
        #   AND NOT [6] AND [7]
        # z3 solution: roads = 2, first_known = True, first_blocked = False,
        #   first_has_data = True, second_known = True, joined = False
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

    def test_two_roads(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND [5]
        #   AND NOT [6] AND NOT [7]
        # z3 solution: roads = 2, first_known = True, first_blocked = False,
        #   first_has_data = True, second_known = True, joined = True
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

    def test_no_data_second_missing(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND [5] AND
        #   [6]
        # z3 solution: roads = 2, first_known = True, first_blocked = False,
        #   first_has_data = False, second_known = False, joined = False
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

    def test_no_data_not_joined(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND [5] AND
        #   NOT [6] AND [7]
        # z3 solution: roads = 2, first_known = True, first_blocked = False,
        #   first_has_data = False, second_known = True, joined = False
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

    def test_no_data_two_roads(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND [5] AND
        #   NOT [6] AND NOT [7]
        # z3 solution: roads = 2, first_known = True, first_blocked = False,
        #   first_has_data = False, second_known = True, joined = True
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

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Expected: z3 solves all 11 path conditions, the solved inputs take 11
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 11 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(score_route, lambda: run(**values)))
        self.assertEqual(len(traces), 11)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

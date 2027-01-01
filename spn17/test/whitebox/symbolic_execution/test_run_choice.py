"""White-box testing, symbolic execution.

Function: traffic_app.menu.run_choice
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] choice is not in OPTIONS
    [2] choice == 5
    [3] the feature raises NotImplementedError
    [4] choice == 1
    [5] the typed time is blank
    [6] choice == 2
    [7] choice == 3
    [8] there is no route
    [9] there is an alternative route

Symbolic execution tree:
    [1]?
      yes:
        => path not_an_option
      no:
        [2]?
          yes:
            => path exit
          no:
            [3]?
              yes:
                => path unfinished
              no:
                [4]?
                  yes:
                    [5]?
                      yes:
                        => path traffic_now
                      no:
                        => path traffic_time
                  no:
                    [6]?
                      yes:
                        => path incident
                      no:
                        [7]?
                          yes:
                            => path summary
                          no:
                            [8]?
                              yes:
                                => path no_route
                              no:
                                [9]?
                                  yes:
                                    => path two_routes
                                  no:
                                    => path one_route
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import (
    road,
    run_unfinished,
    sample,
    trace_path,
    with_input,
)
from traffic_app.menu import run_choice


SYMBOLS = {
    "choice": "Int",
    "is_finished": "Bool",
    "time_given": "Bool",
    "routes": "Int",
}
DOMAIN = ["choice >= -9", "choice <= 9", "routes >= 0", "routes <= 2"]
CONDITIONS = {
    1: "Or(choice < 1, choice > 5)",
    2: "choice == 5",
    3: "Not(is_finished)",
    4: "choice == 1",
    5: "Not(time_given)",
    6: "choice == 2",
    7: "choice == 3",
    8: "routes == 0",
    9: "routes == 2",
}
PATHS = {
    "not_an_option": [1],
    "exit": [-1, 2],
    "unfinished": [-1, -2, 3],
    "traffic_now": [-1, -2, -3, 4, 5],
    "traffic_time": [-1, -2, -3, 4, -5],
    "incident": [-1, -2, -3, -4, 6],
    "summary": [-1, -2, -3, -4, -6, 7],
    "no_route": [-1, -2, -3, -4, -6, -7, 8],
    "two_routes": [-1, -2, -3, -4, -6, -7, -8, 9],
    "one_route": [-1, -2, -3, -4, -6, -7, -8, -9],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(choice, is_finished, time_given, routes):
    """Build the inputs from the symbols and call the function."""
    between = [road("R1"), road("R2", distance=2.0)][:routes]
    data = sample(
        roads=[road("R7", "I3", "I4")] + between, traffic=[], incidents=[]
    )
    if choice in (1, 2, 3, 4) and not is_finished:
        return run_unfinished(data, choice)
    answers = {
        1: ["R7", "medium", "2026-12-31T11:00:00" if time_given else ""],
        2: ["N6", "R7", "Fallen tree", "low"],
        4: ["I1", "I2"],
    }
    return with_input(answers.get(choice, []), run_choice, data, choice)


class RunChoiceSymbolicExecutionTest(unittest.TestCase):

    def test_not_an_option(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Path condition: [1]
        # z3 solution: choice = 0, is_finished = False, time_given = False,
        #   routes = 0
        # Expected: ValueError containing "is not an option"
        # Actual: ValueError: 0 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "is not an option"):
            run(choice=0, is_finished=False, time_given=False, routes=0)

    def test_exit(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Path condition: NOT [1] AND [2]
        # z3 solution: choice = 5, is_finished = False, time_given = False,
        #   routes = 0
        # Expected: "Goodbye."
        # Actual: "Goodbye."
        result = run(choice=5, is_finished=False, time_given=False, routes=0)
        self.assertEqual(result, "Goodbye.")

    def test_unfinished(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # z3 solution: choice = 1, is_finished = False, time_given = False,
        #   routes = 0
        # Expected: "Add a traffic update is not available yet."
        # Actual: "Add a traffic update is not available yet."
        result = run(choice=1, is_finished=False, time_given=False, routes=0)
        self.assertEqual(result, "Add a traffic update is not available yet.")

    def test_traffic_now(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND [5]
        # z3 solution: choice = 1, is_finished = True, time_given = False,
        #   routes = 0
        # Expected: text matching "^Recorded medium traffic on R7 at 2"
        # Actual: text matching the pattern
        result = run(choice=1, is_finished=True, time_given=False, routes=0)
        self.assertRegex(result, "^Recorded medium traffic on R7 at 2")

    def test_traffic_time(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5]
        # z3 solution: choice = 1, is_finished = True, time_given = True,
        #   routes = 0
        # Expected: "Recorded medium traffic on R7 at 2026-12-31T11:00:00."
        # Actual: "Recorded medium traffic on R7 at 2026-12-31T11:00:00."
        result = run(choice=1, is_finished=True, time_given=True, routes=0)
        self.assertEqual(
            result, "Recorded medium traffic on R7 at 2026-12-31T11:00:00."
        )

    def test_incident(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND [6]
        # z3 solution: choice = 2, is_finished = True, time_given = False,
        #   routes = 0
        # Expected: "Reported incident N6 on R7. Priority: low."
        # Actual: "Reported incident N6 on R7. Priority: low."
        result = run(choice=2, is_finished=True, time_given=False, routes=0)
        self.assertEqual(result, "Reported incident N6 on R7. Priority: low.")

    def test_summary(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [6] AND [7]
        # z3 solution: choice = 3, is_finished = True, time_given = False,
        #   routes = 0
        # Expected: "City traffic: light. Low 0, medium 0, high 0, no data 1."
        # Actual: "City traffic: light. Low 0, medium 0, high 0, no data 1."
        result = run(choice=3, is_finished=True, time_given=False, routes=0)
        self.assertEqual(
            result, "City traffic: light. Low 0, medium 0, high 0, no data 1."
        )

    def test_no_route(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [6] AND NOT [7] AND [8]
        # z3 solution: choice = 4, is_finished = True, time_given = False,
        #   routes = 0
        # Expected: "No route. No roads connect I1 and I2."
        # Actual: "No route. No roads connect I1 and I2."
        result = run(choice=4, is_finished=True, time_given=False, routes=0)
        self.assertEqual(result, "No route. No roads connect I1 and I2.")

    def test_two_routes(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [6] AND NOT [7] AND NOT [8] AND [9]
        # z3 solution: choice = 4, is_finished = True, time_given = False,
        #   routes = 2
        # Expected: "Best route: R1 (score 1.0). Alternative: R2 (score 2.0)."
        # Actual: "Best route: R1 (score 1.0). Alternative: R2 (score 2.0)."
        result = run(choice=4, is_finished=True, time_given=False, routes=2)
        self.assertEqual(
            result, "Best route: R1 (score 1.0). Alternative: R2 (score 2.0)."
        )

    def test_one_route(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [6] AND NOT [7] AND NOT [8] AND NOT [9]
        # z3 solution: choice = 4, is_finished = True, time_given = False,
        #   routes = 1
        # Expected: "Best route: R1 (score 1.0)."
        # Actual: "Best route: R1 (score 1.0)."
        result = run(choice=4, is_finished=True, time_given=False, routes=1)
        self.assertEqual(result, "Best route: R1 (score 1.0).")

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Expected: z3 solves all 10 path conditions, the solved inputs take 10
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 10 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(run_choice, lambda: run(**values)))
        self.assertEqual(len(traces), 10)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

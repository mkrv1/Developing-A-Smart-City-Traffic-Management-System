"""White-box testing, concolic testing.

Function: traffic_app.menu.run_choice
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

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
SEED = {"choice": 4, "is_finished": True, "time_given": False, "routes": 1}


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


class RunChoiceConcolicTest(unittest.TestCase):

    def test_iteration_1_one_route(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [6] AND NOT [7] AND NOT [8] AND NOT [9]
        # Expected: "Best route: R1 (score 1.0)."
        # Actual: "Best route: R1 (score 1.0)."
        result = run(choice=4, is_finished=True, time_given=False, routes=1)
        self.assertEqual(result, "Best route: R1 (score 1.0).")

    def test_iteration_2_two_routes(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # From iteration 1: keep NOT [1] AND NOT [2] AND NOT [3] AND NOT [4]
        #   AND NOT [6] AND NOT [7] AND NOT [8], negate [9] and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [6] AND NOT [7] AND NOT [8] AND [9]
        # Expected: "Best route: R1 (score 1.0). Alternative: R2 (score 2.0)."
        # Actual: "Best route: R1 (score 1.0). Alternative: R2 (score 2.0)."
        result = run(choice=4, is_finished=True, time_given=False, routes=2)
        self.assertEqual(
            result, "Best route: R1 (score 1.0). Alternative: R2 (score 2.0)."
        )

    def test_iteration_3_no_route(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # From iteration 1: keep NOT [1] AND NOT [2] AND NOT [3] AND NOT [4]
        #   AND NOT [6] AND NOT [7], negate [8] and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [6] AND NOT [7] AND [8]
        # Expected: "No route. No roads connect I1 and I2."
        # Actual: "No route. No roads connect I1 and I2."
        result = run(choice=4, is_finished=True, time_given=False, routes=0)
        self.assertEqual(result, "No route. No roads connect I1 and I2.")

    def test_iteration_4_summary(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # From iteration 1: keep NOT [1] AND NOT [2] AND NOT [3] AND NOT [4]
        #   AND NOT [6], negate [7] and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [6] AND [7]
        # Expected: "City traffic: light. Low 0, medium 0, high 0, no data 1."
        # Actual: "City traffic: light. Low 0, medium 0, high 0, no data 1."
        result = run(choice=3, is_finished=True, time_given=False, routes=0)
        self.assertEqual(
            result, "City traffic: light. Low 0, medium 0, high 0, no data 1."
        )

    def test_iteration_5_incident(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # From iteration 1: keep NOT [1] AND NOT [2] AND NOT [3] AND NOT [4],
        #   negate [6] and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND [6]
        # Expected: "Reported incident N6 on R7. Priority: low."
        # Actual: "Reported incident N6 on R7. Priority: low."
        result = run(choice=2, is_finished=True, time_given=False, routes=0)
        self.assertEqual(result, "Reported incident N6 on R7. Priority: low.")

    def test_iteration_6_traffic_now(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # From iteration 1: keep NOT [1] AND NOT [2] AND NOT [3], negate [4]
        #   and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND [5]
        # Expected: text matching "^Recorded medium traffic on R7 at 2"
        # Actual: text matching the pattern
        result = run(choice=1, is_finished=True, time_given=False, routes=0)
        self.assertRegex(result, "^Recorded medium traffic on R7 at 2")

    def test_iteration_7_unfinished(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # From iteration 1: keep NOT [1] AND NOT [2], negate [3] and solve
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # Expected: "Add a traffic update is not available yet."
        # Actual: "Add a traffic update is not available yet."
        result = run(choice=1, is_finished=False, time_given=False, routes=0)
        self.assertEqual(result, "Add a traffic update is not available yet.")

    def test_iteration_8_exit(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # From iteration 1: keep NOT [1], negate [2] and solve
        # Path condition: NOT [1] AND [2]
        # Expected: "Goodbye."
        # Actual: "Goodbye."
        result = run(choice=5, is_finished=False, time_given=False, routes=0)
        self.assertEqual(result, "Goodbye.")

    def test_iteration_9_not_an_option(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
        # Expected: ValueError containing "is not an option"
        # Actual: ValueError: 6 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "is not an option"):
            run(choice=6, is_finished=False, time_given=False, routes=0)

    def test_iteration_10_traffic_time(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # From iteration 6: keep NOT [1] AND NOT [2] AND NOT [3] AND [4],
        #   negate [5] and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5]
        # Expected: "Recorded medium traffic on R7 at 2026-12-31T11:00:00."
        # Actual: "Recorded medium traffic on R7 at 2026-12-31T11:00:00."
        result = run(choice=1, is_finished=True, time_given=True, routes=0)
        self.assertEqual(
            result, "Recorded medium traffic on R7 at 2026-12-31T11:00:00."
        )

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Expected: starting from SEED, negating and solving finds all 10
        #   paths, and each one executes different lines
        # Actual: 10 paths, 10 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(run_choice, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 10)


if __name__ == "__main__":
    unittest.main()

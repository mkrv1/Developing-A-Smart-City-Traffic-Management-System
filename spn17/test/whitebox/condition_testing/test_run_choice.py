"""White-box testing, condition testing.

Function: traffic_app.menu.run_choice
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] choice not in OPTIONS
    a=T: test_not_an_option
    a=F: test_two_routes

Condition 2:
    [a] choice == 5
    a=T: test_exit
    a=F: test_two_routes

Condition 3 (in _add_traffic_update):
    [a] updated_at
    a=T: test_traffic_time
    a=F: test_traffic_now

Condition 4 (in _suggest_route):
    [a] best is None
    a=T: test_no_route
    a=F: test_two_routes

Condition 5 (in _suggest_route):
    [a] other is not None
    a=T: test_two_routes
    a=F: test_one_route
"""

import unittest

from testing_helpers import incident, road, sample, with_input
from traffic_app.menu import run_choice


class RunChoiceConditionTest(unittest.TestCase):

    def test_two_routes(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Conditions: 1: a=F; 2: a=F; 4: a=F; 5: a=T
        data = sample(
            roads=[road("R1"), road("R2", distance=2.0)],
            traffic=[],
            incidents=[],
        )
        # Expected: "Best route: R1 (score 1.0). Alternative: R2 (score 2.0)."
        # Actual: "Best route: R1 (score 1.0). Alternative: R2 (score 2.0)."
        result = with_input(["I1", "I2"], run_choice, data, 4)
        self.assertEqual(
            result, "Best route: R1 (score 1.0). Alternative: R2 (score 2.0)."
        )

    def test_not_an_option(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Conditions: 1: a=T
        data = sample()
        # Expected: ValueError containing "0 is not an option"
        # Actual: ValueError: 0 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "0 is not an option"):
            run_choice(data, 0)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_exit(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Conditions: 2: a=T
        data = sample()
        # Expected: "Goodbye."
        # Actual: "Goodbye."
        result = run_choice(data, 5)
        self.assertEqual(result, "Goodbye.")

    def test_traffic_now(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Conditions: 3: a=F
        data = sample()
        # Expected: text matching "^Recorded medium traffic on R7 at 2"
        # Actual: text matching the pattern
        result = with_input(["R7", "medium", " "], run_choice, data, 1)
        self.assertRegex(result, "^Recorded medium traffic on R7 at 2")

    def test_traffic_time(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Conditions: 3: a=T
        data = sample()
        # Expected: "Recorded medium traffic on R7 at 2026-12-31T11:00:00."
        # Actual: "Recorded medium traffic on R7 at 2026-12-31T11:00:00."
        result = with_input(
            ["R7", "medium", "2026-12-31T11:00:00"], run_choice, data, 1
        )
        self.assertEqual(
            result, "Recorded medium traffic on R7 at 2026-12-31T11:00:00."
        )

    def test_no_route(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Conditions: 4: a=T
        data = sample(
            roads=[road("R1")], incidents=[incident("N1", severity="high")]
        )
        # Expected: "No route. All routes are blocked by incidents."
        # Actual: "No route. All routes are blocked by incidents."
        result = with_input(["I1", "I2"], run_choice, data, 4)
        self.assertEqual(
            result, "No route. All routes are blocked by incidents."
        )

    def test_one_route(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Conditions: 5: a=F
        data = sample(roads=[road("R1")], traffic=[], incidents=[])
        # Expected: "Best route: R1 (score 1.0)."
        # Actual: "Best route: R1 (score 1.0)."
        result = with_input(["I1", "I2"], run_choice, data, 4)
        self.assertEqual(result, "Best route: R1 (score 1.0).")


if __name__ == "__main__":
    unittest.main()

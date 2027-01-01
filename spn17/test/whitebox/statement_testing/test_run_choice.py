"""White-box testing, statement testing.

Function: traffic_app.menu.run_choice
Tool: unittest, coverage.py

The function and its helpers (_ask, _add_traffic_update, _report_incident,
_view_congestion, _suggest_route) have 34 statements. Together the tests below
execute all of them: 34 / 34 = 100% statement coverage.
"""

import unittest

from testing_helpers import incident, road, run_unfinished, sample, with_input
from traffic_app.menu import run_choice


class RunChoiceStatementTest(unittest.TestCase):

    def test_two_routes(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Statements: 14 new, 14 of 34 covered so far (41%)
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

    def test_traffic_now(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Statements: 7 new, 21 of 34 covered so far (61%)
        data = sample()
        # Expected: text matching "^Recorded medium traffic on R7 at 2"
        # Actual: text matching the pattern
        result = with_input(["R7", "medium", " "], run_choice, data, 1)
        self.assertRegex(result, "^Recorded medium traffic on R7 at 2")

    def test_incident(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Statements: 7 new, 28 of 34 covered so far (82%)
        data = sample()
        # Expected: "Reported incident N6 on R7. Priority: low."
        # Actual: "Reported incident N6 on R7. Priority: low."
        result = with_input(
            ["N6", "R7", "Fallen tree", "low"], run_choice, data, 2
        )
        self.assertEqual(result, "Reported incident N6 on R7. Priority: low.")

    def test_summary(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Statements: 2 new, 30 of 34 covered so far (88%)
        data = sample(roads=[])
        # Expected: "City traffic: no roads. Low 0, medium 0, high 0, no data
        #   0."
        # Actual: "City traffic: no roads. Low 0, medium 0, high 0, no data 0."
        result = run_choice(data, 3)
        self.assertEqual(
            result,
            "City traffic: no roads. Low 0, medium 0, high 0, no data 0.",
        )

    def test_not_an_option(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Statements: 1 new, 31 of 34 covered so far (91%)
        data = sample()
        # Expected: ValueError containing "0 is not an option"
        # Actual: ValueError: 0 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "0 is not an option"):
            run_choice(data, 0)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_exit(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Statements: 1 new, 32 of 34 covered so far (94%)
        data = sample()
        # Expected: "Goodbye."
        # Actual: "Goodbye."
        result = run_choice(data, 5)
        self.assertEqual(result, "Goodbye.")

    def test_unfinished(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Statements: 1 new, 33 of 34 covered so far (97%)
        data = sample()
        # Expected: "Suggest a route is not available yet."
        # Actual: "Suggest a route is not available yet."
        result = run_unfinished(data, 4)
        self.assertEqual(result, "Suggest a route is not available yet.")

    def test_no_route(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Statements: 1 new, 34 of 34 covered so far (100%)
        data = sample(
            roads=[road("R1")], incidents=[incident("N1", severity="high")]
        )
        # Expected: "No route. All routes are blocked by incidents."
        # Actual: "No route. All routes are blocked by incidents."
        result = with_input(["I1", "I2"], run_choice, data, 4)
        self.assertEqual(
            result, "No route. All routes are blocked by incidents."
        )


if __name__ == "__main__":
    unittest.main()

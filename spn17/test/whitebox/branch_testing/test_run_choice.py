"""White-box testing, branch testing.

Function: traffic_app.menu.run_choice
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] choice is not in OPTIONS
    [2] choice == 5
    [3] the feature raises NotImplementedError
    [4] choice == 1
    [5] the typed time is blank
    [6] choice == 2
    [7] choice == 3
    [8] there is no route
    [9] there is an alternative route

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F, 5T, 5F, 6T, 6F, 7T, 7F, 8T,
8F, 9T, 9F.
"""

import unittest

from testing_helpers import incident, road, run_unfinished, sample, with_input
from traffic_app.menu import run_choice


class RunChoiceBranchTest(unittest.TestCase):

    def test_two_routes(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # New branches: 1F, 2F, 3F, 4F, 6F, 7F, 8F, 9T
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
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # New branches: 4T, 5T
        data = sample()
        # Expected: text matching "^Recorded medium traffic on R7 at 2"
        # Actual: text matching the pattern
        result = with_input(["R7", "medium", " "], run_choice, data, 1)
        self.assertRegex(result, "^Recorded medium traffic on R7 at 2")

    def test_not_an_option(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "0 is not an option"
        # Actual: ValueError: 0 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "0 is not an option"):
            run_choice(data, 0)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_exit(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # New branches: 2T
        data = sample()
        # Expected: "Goodbye."
        # Actual: "Goodbye."
        result = run_choice(data, 5)
        self.assertEqual(result, "Goodbye.")

    def test_unfinished(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # New branches: 3T
        data = sample()
        # Expected: "Suggest a route is not available yet."
        # Actual: "Suggest a route is not available yet."
        result = run_unfinished(data, 4)
        self.assertEqual(result, "Suggest a route is not available yet.")

    def test_traffic_time(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # New branches: 5F
        data = sample()
        # Expected: "Recorded medium traffic on R7 at 2026-12-31T11:00:00."
        # Actual: "Recorded medium traffic on R7 at 2026-12-31T11:00:00."
        result = with_input(
            ["R7", "medium", "2026-12-31T11:00:00"], run_choice, data, 1
        )
        self.assertEqual(
            result, "Recorded medium traffic on R7 at 2026-12-31T11:00:00."
        )

    def test_incident(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # New branches: 6T
        data = sample()
        # Expected: "Reported incident N6 on R7. Priority: low."
        # Actual: "Reported incident N6 on R7. Priority: low."
        result = with_input(
            ["N6", "R7", "Fallen tree", "low"], run_choice, data, 2
        )
        self.assertEqual(result, "Reported incident N6 on R7. Priority: low.")

    def test_summary(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # New branches: 7T
        data = sample(roads=[])
        # Expected: "City traffic: no roads. Low 0, medium 0, high 0, no data
        #   0."
        # Actual: "City traffic: no roads. Low 0, medium 0, high 0, no data 0."
        result = run_choice(data, 3)
        self.assertEqual(
            result,
            "City traffic: no roads. Low 0, medium 0, high 0, no data 0.",
        )

    def test_no_route(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # New branches: 8T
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
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # New branches: 9F
        data = sample(roads=[road("R1")], traffic=[], incidents=[])
        # Expected: "Best route: R1 (score 1.0)."
        # Actual: "Best route: R1 (score 1.0)."
        result = with_input(["I1", "I2"], run_choice, data, 4)
        self.assertEqual(result, "Best route: R1 (score 1.0).")


if __name__ == "__main__":
    unittest.main()

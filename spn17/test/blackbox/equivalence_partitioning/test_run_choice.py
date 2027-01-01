"""Black-box testing, equivalence partitioning.

Function: traffic_app.menu.run_choice
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Choice: each option 1 to 5 / not an option.
    Typed values: valid / rejected by the feature.
    Feature: finished / unfinished.
"""

import unittest

from testing_helpers import road, run_unfinished, sample, with_input
from traffic_app.menu import run_choice


class RunChoiceEquivalencePartitioningTest(unittest.TestCase):

    def test_traffic_update(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Class: valid, option 1, valid
        data = sample()
        # Expected: "Recorded high traffic on R6 at 2026-12-31T10:00:00."
        # Actual: "Recorded high traffic on R6 at 2026-12-31T10:00:00."
        result = with_input(
            ["R6", "High", "2026-12-31T10:00:00"], run_choice, data, 1
        )
        self.assertEqual(
            result, "Recorded high traffic on R6 at 2026-12-31T10:00:00."
        )
        self.assertEqual(len(data["traffic"]), 7)

    def test_traffic_time_blank(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Class: valid, option 1, time left blank = now
        data = sample()
        # Expected: text matching "^Recorded low traffic on R6 at 2"
        # Actual: text matching the pattern
        result = with_input(["R6", "low", ""], run_choice, data, 1)
        self.assertRegex(result, "^Recorded low traffic on R6 at 2")
        self.assertEqual(data["traffic"][-1]["level"], "low")

    def test_traffic_rejected(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Class: invalid, option 1, unknown road
        data = sample()
        # Expected: ValueError containing "Road R9 does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "Road R9 does not exist"):
            with_input(
                ["R9", "low", "2026-12-31T10:00:00"], run_choice, data, 1
            )
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_report_incident(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Class: valid, option 2, valid
        data = sample()
        # Expected: "Reported incident N5 on R3. Priority: high."
        # Actual: "Reported incident N5 on R3. Priority: high."
        result = with_input(
            ["N5", "R3", "Burst water main", "HIGH"], run_choice, data, 2
        )
        self.assertEqual(result, "Reported incident N5 on R3. Priority: high.")
        self.assertEqual(data["incidents"][-1]["severity"], "high")

    def test_congestion(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Class: valid, option 3
        data = sample()
        # Expected: "City traffic: moderate. Low 2, medium 2, high 1, no data
        #   2."
        # Actual: "City traffic: moderate. Low 2, medium 2, high 1, no data 2."
        result = run_choice(data, 3)
        self.assertEqual(
            result,
            "City traffic: moderate. Low 2, medium 2, high 1, no data 2.",
        )

    def test_route(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Class: valid, option 4, two or more routes
        data = sample()
        # Expected: "Best route: R1 > R2 (score 3.6). Alternative: R3 (score
        #   3.75)."
        # Actual: "Best route: R1 > R2 (score 3.6). Alternative: R3 (score
        #   3.75)."
        result = with_input(["I1", "I3"], run_choice, data, 4)
        self.assertEqual(
            result,
            "Best route: R1 > R2 (score 3.6). Alternative: R3 (score 3.75).",
        )

    def test_no_route(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Class: valid, option 4, all routes blocked
        data = sample(roads=[road("R4", "I3", "I4")])
        # Expected: "No route. All routes are blocked by incidents."
        # Actual: "No route. All routes are blocked by incidents."
        result = with_input(["I3", "I4"], run_choice, data, 4)
        self.assertEqual(
            result, "No route. All routes are blocked by incidents."
        )

    def test_exit(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Class: valid, option 5
        data = sample()
        # Expected: "Goodbye."
        # Actual: "Goodbye."
        result = run_choice(data, 5)
        self.assertEqual(result, "Goodbye.")

    def test_not_an_option(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Class: invalid, not an option
        data = sample()
        # Expected: ValueError containing "6 is not an option"
        # Actual: ValueError: 6 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "6 is not an option"):
            run_choice(data, 6)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_unfinished(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Class: valid, feature unfinished
        data = sample()
        # Expected: "View congestion summary is not available yet."
        # Actual: "View congestion summary is not available yet."
        result = run_unfinished(data, 3)
        self.assertEqual(
            result, "View congestion summary is not available yet."
        )


if __name__ == "__main__":
    unittest.main()

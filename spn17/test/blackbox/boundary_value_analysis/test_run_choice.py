"""Black-box testing, boundary value analysis.

Function: traffic_app.menu.run_choice
Tool: unittest, coverage.py

Range: option number, valid range 1 to 5 (a = 1, b = 5).
"""

import unittest

from testing_helpers import sample, with_input
from traffic_app.menu import run_choice


class RunChoiceBoundaryValueAnalysisTest(unittest.TestCase):

    def test_low_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Boundary value: random low value less than a: -4
        data = sample()
        # Expected: ValueError containing "-4 is not an option"
        # Actual: ValueError: -4 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "-4 is not an option"):
            run_choice(data, -4)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_just_below_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Boundary value: just below a: 0
        data = sample()
        # Expected: ValueError containing "0 is not an option"
        # Actual: ValueError: 0 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "0 is not an option"):
            run_choice(data, 0)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Boundary value: a itself: 1
        data = sample()
        # Expected: "Recorded low traffic on R6 at 2026-12-31T10:00:00."
        # Actual: "Recorded low traffic on R6 at 2026-12-31T10:00:00."
        result = with_input(
            ["R6", "low", "2026-12-31T10:00:00"], run_choice, data, 1
        )
        self.assertEqual(
            result, "Recorded low traffic on R6 at 2026-12-31T10:00:00."
        )

    def test_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Boundary value: just above a: 2
        data = sample()
        # Expected: "Reported incident N5 on R7. Priority: low."
        # Actual: "Reported incident N5 on R7. Priority: low."
        result = with_input(
            ["N5", "R7", "Fallen tree", "low"], run_choice, data, 2
        )
        self.assertEqual(result, "Reported incident N5 on R7. Priority: low.")

    def test_middle(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Boundary value: between a and b: 3
        data = sample()
        # Expected: "City traffic: moderate. Low 2, medium 2, high 1, no data
        #   2."
        # Actual: "City traffic: moderate. Low 2, medium 2, high 1, no data 2."
        result = run_choice(data, 3)
        self.assertEqual(
            result,
            "City traffic: moderate. Low 2, medium 2, high 1, no data 2.",
        )

    def test_just_below_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Boundary value: just below b: 4
        data = sample(roads=[])
        # Expected: "No route. No roads connect I1 and I2."
        # Actual: "No route. No roads connect I1 and I2."
        result = with_input(["I1", "I2"], run_choice, data, 4)
        self.assertEqual(result, "No route. No roads connect I1 and I2.")

    def test_at_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Boundary value: b itself: 5
        data = sample()
        # Expected: "Goodbye."
        # Actual: "Goodbye."
        result = run_choice(data, 5)
        self.assertEqual(result, "Goodbye.")

    def test_just_above_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Boundary value: just above b: 6
        data = sample()
        # Expected: ValueError containing "6 is not an option"
        # Actual: ValueError: 6 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "6 is not an option"):
            run_choice(data, 6)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_high_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Boundary value: random high value above b: 41
        data = sample()
        # Expected: ValueError containing "41 is not an option"
        # Actual: ValueError: 41 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "41 is not an option"):
            run_choice(data, 41)
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()

"""Black-box testing, boundary value analysis.

Function: traffic_app.menu.show_menu
Tool: unittest, coverage.py

Range: option number typed first, valid range 1 to 5 (a = 1, b = 5).
"""

import unittest

from testing_helpers import menu_session


class ShowMenuBoundaryValueAnalysisTest(unittest.TestCase):

    def test_just_below_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Boundary value: just below a: 0
        # Expected: "Error: 0 is not an option" in result["output"] is True
        # Actual: "Error: 0 is not an option" in result["output"] is True
        result = menu_session(["0", "5"])
        self.assertIn("Error: 0 is not an option", result["output"])

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Boundary value: a itself: 1
        # Expected: "Recorded low traffic on R6" in result["output"] is True
        # Actual: "Recorded low traffic on R6" in result["output"] is True
        result = menu_session(["1", "R6", "low", "2026-12-31T10:00:00", "5"])
        self.assertIn("Recorded low traffic on R6", result["output"])

    def test_middle(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Boundary value: between a and b: 3
        # Expected: "City traffic: moderate" in result["output"] is True
        # Actual: "City traffic: moderate" in result["output"] is True
        result = menu_session(["3", "5"])
        self.assertIn("City traffic: moderate", result["output"])

    def test_at_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Boundary value: b itself: 5
        # Expected: result["output"].count("5. Exit") is 1
        # Actual: result["output"].count("5. Exit") is 1
        result = menu_session(["5"])
        self.assertEqual(result["output"].count("5. Exit"), 1)

    def test_just_above_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Boundary value: just above b: 6
        # Expected: "Error: 6 is not an option" in result["output"] is True
        # Actual: "Error: 6 is not an option" in result["output"] is True
        result = menu_session(["6", "5"])
        self.assertIn("Error: 6 is not an option", result["output"])


if __name__ == "__main__":
    unittest.main()

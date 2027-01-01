"""Black-box testing, boundary value analysis.

Function: main.main
Tool: unittest, coverage.py

Range: options used before Exit (a = 0, no upper limit), and size of the saved
file.
"""

import unittest

from testing_helpers import main_session


class MainBoundaryValueAnalysisTest(unittest.TestCase):

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: main.main
        # Boundary value: a itself: 0 options, then Exit
        # Expected: result["output"].count("5. Exit") is 1
        # Actual: result["output"].count("5. Exit") is 1
        result = main_session(["5"])
        self.assertEqual(result["output"].count("5. Exit"), 1)

    def test_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: main.main
        # Boundary value: just above a: 1 option, then Exit
        # Expected: result["output"].count("5. Exit") is 2
        # Actual: result["output"].count("5. Exit") is 2
        result = main_session(["3", "5"])
        self.assertEqual(result["output"].count("5. Exit"), 2)

    def test_middle(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: main.main
        # Boundary value: 3 options, then Exit
        # Expected: result["output"].count("5. Exit") is 4
        # Actual: result["output"].count("5. Exit") is 4
        result = main_session(["3", "3", "3", "5"])
        self.assertEqual(result["output"].count("5. Exit"), 4)

    def test_empty_file(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: main.main
        # Boundary value: saved file of 0 characters
        # Expected: "Could not start: " in result["output"] is True
        # Actual: "Could not start: " in result["output"] is True
        result = main_session([], "")
        self.assertIn("Could not start: ", result["output"])


if __name__ == "__main__":
    unittest.main()

"""White-box testing, loop testing.

Function: main.main
Tool: unittest, coverage.py

Loop under test: the menu loop started by main: one pass each time the menu is
shown.
"""

import unittest

from testing_helpers import main_session


class MainLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: main.main
        # Passes through the loop: 0, a damaged file stops the menu before the
        #   loop
        # Expected: "5. Exit" in result["output"] is False
        # Actual: "5. Exit" in result["output"] is False
        result = main_session([], "{broken")
        self.assertNotIn("5. Exit", result["output"])

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: main.main
        # Passes through the loop: 1
        # Expected: result["output"].count("5. Exit") is 1
        # Actual: result["output"].count("5. Exit") is 1
        result = main_session(["5"])
        self.assertEqual(result["output"].count("5. Exit"), 1)

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: main.main
        # Passes through the loop: 2
        # Expected: result["output"].count("5. Exit") is 2
        # Actual: result["output"].count("5. Exit") is 2
        result = main_session(["3", "5"])
        self.assertEqual(result["output"].count("5. Exit"), 2)

    def test_passes_many(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: main.main
        # Passes through the loop: m = 4
        # Expected: result["output"].count("5. Exit") is 4
        # Actual: result["output"].count("5. Exit") is 4
        result = main_session(["3", "x", "3", "5"])
        self.assertEqual(result["output"].count("5. Exit"), 4)


if __name__ == "__main__":
    unittest.main()

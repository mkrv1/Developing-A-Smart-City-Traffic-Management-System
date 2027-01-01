"""White-box testing, loop testing.

Function: traffic_app.menu.show_menu
Tool: unittest, coverage.py

Loop under test: while choice != 5: one pass each time the menu is shown.
"""

import unittest

from testing_helpers import menu_session


class ShowMenuLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Passes through the loop: 0, a damaged file stops the function before
        #   the loop
        # Expected: ValueError containing "not valid JSON"
        # Actual: ValueError: /tmp/tmpx2qgt359/traffic_data.json is not valid
        #   JSON: Expecting property name enclosed in double quotes: line 1
        #   column 2 (char 1)
        with self.assertRaisesRegex(ValueError, "not valid JSON"):
            menu_session([], "{broken")

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Passes through the loop: 1
        # Expected: result["output"].count("5. Exit") is 1
        # Actual: result["output"].count("5. Exit") is 1
        result = menu_session(["5"])
        self.assertEqual(result["output"].count("5. Exit"), 1)

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Passes through the loop: 2
        # Expected: result["output"].count("5. Exit") is 2
        # Actual: result["output"].count("5. Exit") is 2
        result = menu_session(["3", "5"])
        self.assertEqual(result["output"].count("5. Exit"), 2)

    def test_passes_many(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Passes through the loop: m = 5, with errors in between
        # Expected: result["output"].count("5. Exit") is 5
        # Actual: result["output"].count("5. Exit") is 5
        result = menu_session(["3", "x", "9", "3", "5"])
        self.assertEqual(result["output"].count("5. Exit"), 5)


if __name__ == "__main__":
    unittest.main()

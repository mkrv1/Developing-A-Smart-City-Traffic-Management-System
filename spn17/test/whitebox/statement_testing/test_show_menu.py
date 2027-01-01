"""White-box testing, statement testing.

Function: traffic_app.menu.show_menu
Tool: unittest, coverage.py

The function has 13 statements. Together the tests below execute all of them:
13 / 13 = 100% statement coverage.
"""

import unittest

from testing_helpers import menu_session


class ShowMenuStatementTest(unittest.TestCase):

    def test_new_error(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Statements: 12 new, 12 of 13 covered so far (92%)
        # Expected: "Error: 7 is not an option" in result["output"] is True
        # Actual: "Error: 7 is not an option" in result["output"] is True
        result = menu_session(["7", "5"])
        self.assertIn("Error: 7 is not an option", result["output"])

    def test_damaged(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Statements: 1 new, 13 of 13 covered so far (100%)
        # Expected: ValueError containing "must contain a JSON object"
        # Actual: ValueError: /tmp/tmp98etqmiw/traffic_data.json must contain a
        #   JSON object.
        with self.assertRaisesRegex(ValueError, "must contain a JSON object"):
            menu_session(["5"], "[]")


if __name__ == "__main__":
    unittest.main()

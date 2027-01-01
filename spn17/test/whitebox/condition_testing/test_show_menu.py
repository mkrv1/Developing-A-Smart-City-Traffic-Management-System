"""White-box testing, condition testing.

Function: traffic_app.menu.show_menu
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] os.path.exists(DATA_PATH)
    a=T: test_existing_exit
    a=F: test_new_error

Condition 2:
    [a] choice != 5
    a=T: test_existing_exit
    a=F: test_existing_exit
"""

import unittest

from testing_helpers import menu_session


class ShowMenuConditionTest(unittest.TestCase):

    def test_existing_exit(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Conditions: 1: a=T; 2: a=F; 2: a=T
        # Expected: result["saved"]["roads"] is []
        # Actual: result["saved"]["roads"] is []
        result = menu_session(["5"], "{}")
        self.assertEqual(result["saved"]["roads"], [])

    def test_new_error(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Conditions: 1: a=F
        # Expected: "Error: 7 is not an option" in result["output"] is True
        # Actual: "Error: 7 is not an option" in result["output"] is True
        result = menu_session(["7", "5"])
        self.assertIn("Error: 7 is not an option", result["output"])


if __name__ == "__main__":
    unittest.main()

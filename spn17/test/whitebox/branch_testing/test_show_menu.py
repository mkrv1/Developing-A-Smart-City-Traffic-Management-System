"""White-box testing, branch testing.

Function: traffic_app.menu.show_menu
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] the working file exists
    [2] the working file is not valid
    [3] the first choice is invalid or its feature raises ValueError
    [4] the first choice is 5

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F.
"""

import unittest

from testing_helpers import menu_session


class ShowMenuBranchTest(unittest.TestCase):

    def test_existing_exit(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # New branches: 1T, 2F, 3F, 4T
        # Expected: result["saved"]["roads"] is []
        # Actual: result["saved"]["roads"] is []
        result = menu_session(["5"], "{}")
        self.assertEqual(result["saved"]["roads"], [])

    def test_new_error(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # New branches: 1F, 3T
        # Expected: "Error: 7 is not an option" in result["output"] is True
        # Actual: "Error: 7 is not an option" in result["output"] is True
        result = menu_session(["7", "5"])
        self.assertIn("Error: 7 is not an option", result["output"])

    def test_damaged(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # New branches: 2T
        # Expected: ValueError containing "must contain a JSON object"
        # Actual: ValueError: /tmp/tmpg0y3jnpo/traffic_data.json must contain a
        #   JSON object.
        with self.assertRaisesRegex(ValueError, "must contain a JSON object"):
            menu_session(["5"], "[]")

    def test_new_option(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # New branches: 4F
        # Expected: "City traffic: moderate" in result["output"] is True
        # Actual: "City traffic: moderate" in result["output"] is True
        result = menu_session(["3", "5"])
        self.assertIn("City traffic: moderate", result["output"])


if __name__ == "__main__":
    unittest.main()

"""Black-box testing, equivalence partitioning.

Function: traffic_app.menu.show_menu
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Working file: missing / valid / damaged.
    First choice: exit / valid option / invalid.
    Feature result: success / rejected.
"""

import json
import unittest

from testing_helpers import menu_session, sample


class ShowMenuEquivalencePartitioningTest(unittest.TestCase):

    def test_first_run_exit(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Class: valid, file missing, exit at once
        # Expected: result["saved"] is sample()
        # Actual: result["saved"] is {"intersections": [{"id": "I1", "name":
        #   "Station"}, {"id": "I2", "name": "Market"}, {"id": "I3", "name":
        #   "Hospital"}, {"id": "I4", "name": "School"}, {"id": "I5", "name":
        #   "Stadium"}], "roads": [{"id": "R1", "name": "Station Roa...
        result = menu_session(["5"])
        self.assertEqual(result["saved"], sample())
        self.assertIn("Goodbye.", result["output"])

    def test_existing_file(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Class: valid, file valid
        # Expected: "City traffic: no roads" in result["output"] is True
        # Actual: "City traffic: no roads" in result["output"] is True
        result = menu_session(["3", "5"], json.dumps(sample(roads=[])))
        self.assertIn("City traffic: no roads", result["output"])
        self.assertEqual(result["saved"]["roads"], [])

    def test_update_saved(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Class: valid, valid option, then exit
        # Expected: len(result["saved"]["traffic"]) is 7
        # Actual: len(result["saved"]["traffic"]) is 7
        result = menu_session(["1", "R6", "low", "2026-12-31T10:00:00", "5"])
        self.assertEqual(len(result["saved"]["traffic"]), 7)

    def test_invalid_choice(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Class: valid, invalid choice, menu shown again
        # Expected: result["output"].count("5. Exit") is 2
        # Actual: result["output"].count("5. Exit") is 2
        result = menu_session(["x", "5"])
        self.assertEqual(result["output"].count("5. Exit"), 2)
        self.assertIn("Error: 'x' is not a whole number", result["output"])

    def test_rejected_feature(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Class: valid, feature rejects the values, nothing changes
        # Expected: "Error: Road R9 does not exist." in result["output"] is
        #   True
        # Actual: "Error: Road R9 does not exist." in result["output"] is True
        result = menu_session(["1", "R9", "low", "", "5"])
        self.assertIn("Error: Road R9 does not exist.", result["output"])
        self.assertEqual(result["saved"], sample())

    def test_damaged_file(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Class: invalid, file damaged
        # Expected: ValueError containing "not valid JSON"
        # Actual: ValueError: /tmp/tmpvj1yyvgc/traffic_data.json is not valid
        #   JSON: Expecting property name enclosed in double quotes: line 1
        #   column 2 (char 1)
        with self.assertRaisesRegex(ValueError, "not valid JSON"):
            menu_session(["5"], "{broken")


if __name__ == "__main__":
    unittest.main()

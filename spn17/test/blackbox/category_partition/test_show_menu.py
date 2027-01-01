"""Black-box testing, category partition.

Function: traffic_app.menu.show_menu
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/show_menu. TSLgenerator turned it into the 7 test
frames in tsl/show_menu.tsl. Each test below is one of those frames with real
values.
"""

import json
import unittest

from testing_helpers import menu_session, sample


class ShowMenuCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_damaged(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Test frame: 1 <error> Working file = damaged
        # Expected: ValueError containing "not valid JSON"
        # Actual: ValueError: /tmp/tmp1tjvt8ay/traffic_data.json is not valid
        #   JSON: Expecting property name enclosed in double quotes: line 1
        #   column 2 (char 1)
        with self.assertRaisesRegex(ValueError, "not valid JSON"):
            menu_session(["5"], "{broken")

    def test_frame_2_not_an_option(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Test frame: 2 <error> First choice = not an option
        # Expected: result["output"].count("5. Exit") is 2
        # Actual: result["output"].count("5. Exit") is 2
        result = menu_session(["x", "5"])
        self.assertEqual(result["output"].count("5. Exit"), 2)
        self.assertIn("Error: 'x' is not a whole number", result["output"])

    def test_frame_3_rejected(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Test frame: 3 <error> Values = rejected
        # Expected: "Error: Road R9 does not exist." in result["output"] is
        #   True
        # Actual: "Error: Road R9 does not exist." in result["output"] is True
        result = menu_session(["1", "R9", "low", "", "5"])
        self.assertIn("Error: Road R9 does not exist.", result["output"])
        self.assertEqual(result["saved"], sample())

    def test_frame_4_missing_exit_accepted(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Test frame: 4 Working file = missing, First choice = exit, Values =
        #   accepted
        # Expected: result["saved"] is sample()
        # Actual: result["saved"] is {"intersections": [{"id": "I1", "name":
        #   "Station"}, {"id": "I2", "name": "Market"}, {"id": "I3", "name":
        #   "Hospital"}, {"id": "I4", "name": "School"}, {"id": "I5", "name":
        #   "Stadium"}], "roads": [{"id": "R1", "name": "Station Roa...
        result = menu_session(["5"])
        self.assertEqual(result["saved"], sample())
        self.assertIn("Goodbye.", result["output"])

    def test_frame_5_missing_a_valid_option_accepted(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Test frame: 5 Working file = missing, First choice = a valid option,
        #   Values = accepted
        # Expected: len(result["saved"]["traffic"]) is 7
        # Actual: len(result["saved"]["traffic"]) is 7
        result = menu_session(["1", "R6", "low", "2026-12-31T10:00:00", "5"])
        self.assertEqual(len(result["saved"]["traffic"]), 7)

    def test_frame_6_valid_exit_accepted(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Test frame: 6 Working file = valid, First choice = exit, Values =
        #   accepted
        # Expected: result["saved"] is {"intersections": [], "roads": [],
        #   "traffic": [], "incidents": []}
        # Actual: result["saved"] is {"intersections": [], "roads": [],
        #   "traffic": [], "incidents": []}
        result = menu_session(["5"], "{}")
        self.assertEqual(
            result["saved"],
            {"intersections": [], "roads": [], "traffic": [], "incidents": []},
        )

    def test_frame_7_valid_a_valid_option_accepted(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Test frame: 7 Working file = valid, First choice = a valid option,
        #   Values = accepted
        # Expected: "City traffic: no roads" in result["output"] is True
        # Actual: "City traffic: no roads" in result["output"] is True
        result = menu_session(["3", "5"], json.dumps(sample(roads=[])))
        self.assertIn("City traffic: no roads", result["output"])
        self.assertEqual(result["saved"]["roads"], [])


if __name__ == "__main__":
    unittest.main()

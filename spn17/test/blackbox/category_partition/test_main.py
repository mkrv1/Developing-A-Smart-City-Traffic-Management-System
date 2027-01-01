"""Black-box testing, category partition.

Function: main.main
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/main. TSLgenerator turned it into the 5 test
frames in tsl/main.tsl. Each test below is one of those frames with real
values.
"""

import unittest

from testing_helpers import main_session


class MainCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_damaged(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: main.main
        # Test frame: 1 <error> Working file = damaged
        # Expected: "Could not start: " in result["output"] is True
        # Actual: "Could not start: " in result["output"] is True
        result = main_session([], "{broken")
        self.assertIn("Could not start: ", result["output"])
        self.assertEqual(result["saved"], "{broken")

    def test_frame_2_missing_exit_at_once(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: main.main
        # Test frame: 2 Working file = missing, Session = exit at once
        # Expected: "Goodbye." in result["output"] is True
        # Actual: "Goodbye." in result["output"] is True
        result = main_session(["5"])
        self.assertIn("Goodbye.", result["output"])

    def test_frame_3_missing_use_an_option_first(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: main.main
        # Test frame: 3 Working file = missing, Session = use an option first
        # Expected: "City traffic: moderate" in result["output"] is True
        # Actual: "City traffic: moderate" in result["output"] is True
        result = main_session(["3", "5"])
        self.assertIn("City traffic: moderate", result["output"])

    def test_frame_4_valid_exit_at_once(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: main.main
        # Test frame: 4 Working file = valid, Session = exit at once
        # Expected: "Goodbye." in result["output"] is True
        # Actual: "Goodbye." in result["output"] is True
        result = main_session(["5"], "{}")
        self.assertIn("Goodbye.", result["output"])

    def test_frame_5_valid_use_an_option_first(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: main.main
        # Test frame: 5 Working file = valid, Session = use an option first
        # Expected: "City traffic: no roads" in result["output"] is True
        # Actual: "City traffic: no roads" in result["output"] is True
        result = main_session(["3", "5"], "{}")
        self.assertIn("City traffic: no roads", result["output"])


if __name__ == "__main__":
    unittest.main()

"""White-box testing, statement testing.

Function: traffic_app.routes.find_routes
Tool: unittest, coverage.py

The function and its helpers (_walk) have 20 statements. Together the tests
below execute all of them: 20 / 20 = 100% statement coverage.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import find_routes


class FindRoutesStatementTest(unittest.TestCase):

    def test_found(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Statements: 17 new, 17 of 20 covered so far (85%)
        data = sample(roads=[road("R1")], incidents=[])
        # Expected: [["R1"]]
        # Actual: [["R1"]]
        result = find_routes(data, "I1", "I2")
        self.assertEqual(result, [["R1"]])

    def test_no_start(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Statements: 1 new, 18 of 20 covered so far (90%)
        data = sample()
        # Expected: ValueError containing "Unknown intersection: X"
        # Actual: ValueError: Unknown intersection: X.
        with self.assertRaisesRegex(ValueError, "Unknown intersection: X"):
            find_routes(data, "X", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_end(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Statements: 1 new, 19 of 20 covered so far (95%)
        data = sample()
        # Expected: ValueError containing "Unknown intersection: Y"
        # Actual: ValueError: Unknown intersection: Y.
        with self.assertRaisesRegex(ValueError, "Unknown intersection: Y"):
            find_routes(data, "I2", "Y")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_same(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Statements: 1 new, 20 of 20 covered so far (100%)
        data = sample()
        # Expected: ValueError containing "are the same"
        # Actual: ValueError: Start and end are the same.
        with self.assertRaisesRegex(ValueError, "are the same"):
            find_routes(data, "I2", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()

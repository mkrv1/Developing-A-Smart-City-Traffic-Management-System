"""Black-box testing, equivalence partitioning.

Function: traffic_app.routes.find_routes
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Start and end: known / unknown / same.
    Routes: none / one / several.
    Roads on the way: open / blocked by an incident.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import find_routes


class FindRoutesEquivalencePartitioningTest(unittest.TestCase):

    def test_several(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Class: valid, several routes, R4 blocked
        data = sample()
        # Expected: [["R3"], ["R1", "R2"], ["R7", "R6", "R5", "R2"]]
        # Actual: [["R3"], ["R1", "R2"], ["R7", "R6", "R5", "R2"]]
        result = find_routes(data, "I1", "I3")
        self.assertEqual(
            result, [["R3"], ["R1", "R2"], ["R7", "R6", "R5", "R2"]]
        )

    def test_not_blocked(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Class: valid, incident resolved, R4 open again
        data = sample(incidents=[])
        # Expected: ["R4"] in result is True
        # Actual: ["R4"] in result is True
        result = find_routes(data, "I3", "I4")
        self.assertIn(["R4"], result)
        self.assertEqual(len(result), 5)

    def test_one_route(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Class: valid, one route
        data = sample(roads=[road("R1"), road("R2", "I2", "I3")])
        # Expected: [["R1", "R2"]]
        # Actual: [["R1", "R2"]]
        result = find_routes(data, "I1", "I3")
        self.assertEqual(result, [["R1", "R2"]])

    def test_no_route(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Class: valid, no route
        data = sample(roads=[road("R1")])
        # Expected: []
        # Actual: []
        result = find_routes(data, "I1", "I3")
        self.assertEqual(result, [])

    def test_unknown_start(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Class: invalid, start unknown
        data = sample()
        # Expected: ValueError containing "Unknown intersection: I9"
        # Actual: ValueError: Unknown intersection: I9.
        with self.assertRaisesRegex(ValueError, "Unknown intersection: I9"):
            find_routes(data, "I9", "I1")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_unknown_end(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Class: invalid, end unknown
        data = sample()
        # Expected: ValueError containing "Unknown intersection: I9"
        # Actual: ValueError: Unknown intersection: I9.
        with self.assertRaisesRegex(ValueError, "Unknown intersection: I9"):
            find_routes(data, "I1", "I9")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_same_place(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Class: invalid, start = end
        data = sample()
        # Expected: ValueError containing "are the same"
        # Actual: ValueError: Start and end are the same.
        with self.assertRaisesRegex(ValueError, "are the same"):
            find_routes(data, "I1", "I1")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()

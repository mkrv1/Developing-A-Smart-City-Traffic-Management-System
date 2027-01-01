"""White-box testing, condition testing.

Function: traffic_app.routes.find_routes
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] start not in road_map
    a=T: test_no_start
    a=F: test_several

Condition 2:
    [a] end not in road_map
    a=T: test_no_end
    a=F: test_several

Condition 3:
    [a] start == end
    a=T: test_same
    a=F: test_several

Condition 4:
    [a] route_penalty(data, link[1]) is not None
    a=T: test_several
    a=F: test_several

Condition 5 (in _walk):
    [a] current == end
    a=T: test_several
    a=F: test_several

Condition 6 (in _walk):
    [a] neighbour not in visited
    a=T: test_several
    a=F: test_several
"""

import unittest

from testing_helpers import sample
from traffic_app.routes import find_routes


class FindRoutesConditionTest(unittest.TestCase):

    def test_several(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Conditions: 1: a=F; 2: a=F; 3: a=F; 4: a=F; 4: a=T; 5: a=F; 5: a=T;
        #   6: a=F; 6: a=T
        data = sample()
        # Expected: [["R3"], ["R1", "R2"], ["R7", "R6", "R5", "R2"]]
        # Actual: [["R3"], ["R1", "R2"], ["R7", "R6", "R5", "R2"]]
        result = find_routes(data, "I1", "I3")
        self.assertEqual(
            result, [["R3"], ["R1", "R2"], ["R7", "R6", "R5", "R2"]]
        )

    def test_no_start(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Conditions: 1: a=T
        data = sample()
        # Expected: ValueError containing "Unknown intersection: X"
        # Actual: ValueError: Unknown intersection: X.
        with self.assertRaisesRegex(ValueError, "Unknown intersection: X"):
            find_routes(data, "X", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_end(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Conditions: 2: a=T
        data = sample()
        # Expected: ValueError containing "Unknown intersection: Y"
        # Actual: ValueError: Unknown intersection: Y.
        with self.assertRaisesRegex(ValueError, "Unknown intersection: Y"):
            find_routes(data, "I2", "Y")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_same(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Conditions: 3: a=T
        data = sample()
        # Expected: ValueError containing "are the same"
        # Actual: ValueError: Start and end are the same.
        with self.assertRaisesRegex(ValueError, "are the same"):
            find_routes(data, "I2", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()

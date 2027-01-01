"""White-box testing, statement testing.

Function: traffic_app.roads.add_road
Tool: unittest, coverage.py

The function has 4 statements. Together the tests below execute all of them: 4
/ 4 = 100% statement coverage.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import add_road


class AddRoadStatementTest(unittest.TestCase):

    def test_road_added(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Statements: 4 new, 4 of 4 covered so far (100%)
        data = sample()
        # Expected: result is {"id": "R8", "name": "Canal Street", "start":
        #   "I2", "end": "I5", "distance": 4.0}
        # Actual: result is {"id": "R8", "name": "Canal Street", "start": "I2",
        #   "end": "I5", "distance": 4.0}
        result = add_road(data, "R8", "Canal Street", "I2", "I5", 4.0)
        self.assertEqual(
            result,
            {
                "id": "R8",
                "name": "Canal Street",
                "start": "I2",
                "end": "I5",
                "distance": 4.0,
            },
        )
        self.assertEqual(data["roads"][-1], result)


if __name__ == "__main__":
    unittest.main()

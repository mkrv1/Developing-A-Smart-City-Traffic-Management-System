"""White-box testing, loop testing.

Function: traffic_app.incidents.list_active_incidents
Tool: unittest, coverage.py

Loop under test: for incident in list_incidents(data), n incidents.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import list_active_incidents


class ListActiveIncidentsLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # Passes through the loop: 0
        data = sample(incidents=[])
        # Expected: []
        # Actual: []
        result = list_active_incidents(data)
        self.assertEqual(result, [])

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # Passes through the loop: 1
        data = sample(incidents=[incident("N1")])
        # Expected: IDs ["N1"]
        # Actual: IDs ["N1"]
        result = list_active_incidents(data)
        self.assertEqual([item["id"] for item in result], ["N1"])

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # Passes through the loop: 2
        data = sample(incidents=[incident("N1"), incident("N2", active=False)])
        # Expected: IDs ["N1"]
        # Actual: IDs ["N1"]
        result = list_active_incidents(data)
        self.assertEqual([item["id"] for item in result], ["N1"])

    def test_passes_many(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # Passes through the loop: n = 4
        data = sample()
        # Expected: IDs ["N1", "N2", "N4"]
        # Actual: IDs ["N1", "N2", "N4"]
        result = list_active_incidents(data)
        self.assertEqual([item["id"] for item in result], ["N1", "N2", "N4"])


if __name__ == "__main__":
    unittest.main()

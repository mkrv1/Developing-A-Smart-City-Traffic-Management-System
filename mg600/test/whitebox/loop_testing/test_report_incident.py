"""White-box testing, loop testing.

Function: traffic_app.incidents.report_incident
Tool: unittest, coverage.py

Loop under test: inside validate_incident: the search for the ID in the n = 4
incidents.
"""

import unittest

from testing_helpers import sample
from traffic_app.incidents import report_incident


class ReportIncidentLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Passes through the loop: 0
        data = sample(incidents=[])
        # Expected: len(data["incidents"]) is 1
        # Actual: len(data["incidents"]) is 1
        report_incident(data, "N1", "R1", "Fallen tree", "low")
        self.assertEqual(len(data["incidents"]), 1)

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Passes through the loop: 1
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Incident N1 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            report_incident(data, "N1", "R1", "Fallen tree", "low")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Passes through the loop: 2
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Incident N2 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            report_incident(data, "N2", "R1", "Fallen tree", "low")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_passes_all_but_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Passes through the loop: n - 1 = 3
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Incident N3 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            report_incident(data, "N3", "R1", "Fallen tree", "low")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_passes_all(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Passes through the loop: n = 4
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Incident N4 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            report_incident(data, "N4", "R1", "Fallen tree", "low")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_passes_all_no_match(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Passes through the loop: n = 4, not found
        data = sample()
        # Expected: len(data["incidents"]) is 5
        # Actual: len(data["incidents"]) is 5
        report_incident(data, "N5", "R1", "Fallen tree", "low")
        self.assertEqual(len(data["incidents"]), 5)


if __name__ == "__main__":
    unittest.main()

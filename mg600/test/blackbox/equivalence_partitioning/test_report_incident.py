"""Black-box testing, equivalence partitioning.

Function: traffic_app.incidents.report_incident
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    ID: new / existing.
    Road: existing / unknown.
    Description: valid / too short.
    Severity: valid / unknown.
"""

import unittest

from testing_helpers import sample
from traffic_app.incidents import report_incident


class ReportIncidentEquivalencePartitioningTest(unittest.TestCase):

    def test_valid(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Class: valid, all valid
        data = sample()
        # Expected: {"id": "N5", "road_id": "R3", "description": "Burst water
        #   main", "severity": "medium", "active": True}
        # Actual: {"id": "N5", "road_id": "R3", "description": "Burst water
        #   main", "severity": "medium", "active": True}
        result = report_incident(
            data, "N5", "R3", "Burst water main", "medium"
        )
        self.assertEqual(
            result,
            {
                "id": "N5",
                "road_id": "R3",
                "description": "Burst water main",
                "severity": "medium",
                "active": True,
            },
        )
        self.assertEqual(data["incidents"][-1], result)

    def test_first_incident(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Class: valid, no incidents yet
        data = sample(incidents=[])
        # Expected: result["active"] is True
        # Actual: result["active"] is True
        result = report_incident(data, "N1", "R1", "Broken lights", "low")
        self.assertTrue(result["active"])
        self.assertEqual(len(data["incidents"]), 1)

    def test_existing_id(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Class: invalid, ID existing
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Incident N1 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            report_incident(data, "N1", "R3", "Burst water main", "low")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_unknown_road(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Class: invalid, road unknown
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            report_incident(data, "N5", "R9", "Burst water main", "low")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_short_description(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Class: invalid, description too short
        data = sample()
        # Expected: ValueError containing "5 to 200"
        # Actual: ValueError: Description must be 5 to 200 characters.
        with self.assertRaisesRegex(ValueError, "5 to 200"):
            report_incident(data, "N5", "R3", "Jam", "low")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_unknown_severity(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Class: invalid, severity unknown
        data = sample()
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Severity must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            report_incident(data, "N5", "R3", "Burst water main", "")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()

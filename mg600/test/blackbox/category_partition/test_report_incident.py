"""Black-box testing, category partition.

Function: traffic_app.incidents.report_incident
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/report_incident. TSLgenerator turned it into the
6 test frames in tsl/report_incident.tsl. Each test below is one of those
frames with real values.
"""

import unittest

from testing_helpers import sample
from traffic_app.incidents import report_incident


class ReportIncidentCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_already_used(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Test frame: 1 <error> Incident ID = already used
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Incident N1 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            report_incident(data, "N1", "R3", "Burst water main", "low")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_unknown_road(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Test frame: 2 <error> Road = unknown road
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            report_incident(data, "N5", "R9", "Burst water main", "low")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_3_too_short(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Test frame: 3 <error> Description = too short
        data = sample()
        # Expected: ValueError containing "5 to 200"
        # Actual: ValueError: Description must be 5 to 200 characters.
        with self.assertRaisesRegex(ValueError, "5 to 200"):
            report_incident(data, "N5", "R3", "Jam", "low")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_4_unknown_severity(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Test frame: 4 <error> Severity = unknown severity
        data = sample()
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Severity must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            report_incident(data, "N5", "R3", "Burst water main", "")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_5_new_none_existing_normal_valid(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Test frame: 5 Incident ID = new, Stored incidents = none, Road =
        #   existing, Description = normal, Severity = valid
        data = sample(incidents=[])
        # Expected: result["active"] is True
        # Actual: result["active"] is True
        result = report_incident(data, "N1", "R1", "Broken lights", "low")
        self.assertTrue(result["active"])
        self.assertEqual(len(data["incidents"]), 1)

    def test_frame_6_new_some_existing_normal_valid(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Test frame: 6 Incident ID = new, Stored incidents = some, Road =
        #   existing, Description = normal, Severity = valid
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


if __name__ == "__main__":
    unittest.main()

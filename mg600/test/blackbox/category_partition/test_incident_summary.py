"""Black-box testing, category partition.

Function: traffic_app.incidents.incident_summary
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/incident_summary. TSLgenerator turned it into the
6 test frames in tsl/incident_summary.tsl. Each test below is one of those
frames with real values.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import incident_summary


class IncidentSummaryCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_none(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Test frame: 1 <single> Incidents = none
        data = sample(incidents=[])
        # Expected: {"total": 0, "active": 0, "resolved": 0,
        #   "active_by_severity": {"low": 0, "medium": 0, "high": 0},
        #   "roads_affected": []}
        # Actual: {"total": 0, "active": 0, "resolved": 0,
        #   "active_by_severity": {"low": 0, "medium": 0, "high": 0},
        #   "roads_affected": []}
        result = incident_summary(data)
        self.assertEqual(
            result,
            {
                "total": 0,
                "active": 0,
                "resolved": 0,
                "active_by_severity": {"low": 0, "medium": 0, "high": 0},
                "roads_affected": [],
            },
        )

    def test_frame_2_all_resolved(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Test frame: 2 <single> State = all resolved
        data = sample(incidents=[incident("N1", active=False)])
        # Expected: result["resolved"] is 1
        # Actual: result["resolved"] is 1
        result = incident_summary(data)
        self.assertEqual(result["resolved"], 1)
        self.assertEqual(result["roads_affected"], [])

    def test_frame_3_some_all_active_one_road(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Test frame: 3 Incidents = some, State = all active, Roads affected =
        #   one road
        data = sample(incidents=[incident("N1"), incident("N2")])
        # Expected: result["roads_affected"] is ["R1"]
        # Actual: result["roads_affected"] is ["R1"]
        result = incident_summary(data)
        self.assertEqual(result["roads_affected"], ["R1"])
        self.assertEqual(result["active"], 2)

    def test_frame_4_some_all_active_several_roads(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Test frame: 4 Incidents = some, State = all active, Roads affected =
        #   several roads
        data = sample(incidents=[incident("N1", "R1"), incident("N2", "R3")])
        # Expected: result["roads_affected"] is ["R1", "R3"]
        # Actual: result["roads_affected"] is ["R1", "R3"]
        result = incident_summary(data)
        self.assertEqual(result["roads_affected"], ["R1", "R3"])
        self.assertEqual(result["resolved"], 0)

    def test_frame_5_some_mixed_one_road(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Test frame: 5 Incidents = some, State = mixed, Roads affected = one
        #   road
        data = sample(
            incidents=[
                incident("N1", "R1"),
                incident("N2", "R3", active=False),
            ]
        )
        # Expected: result["roads_affected"] is ["R1"]
        # Actual: result["roads_affected"] is ["R1"]
        result = incident_summary(data)
        self.assertEqual(result["roads_affected"], ["R1"])
        self.assertEqual(result["resolved"], 1)

    def test_frame_6_some_mixed_several_roads(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Test frame: 6 Incidents = some, State = mixed, Roads affected =
        #   several roads
        data = sample()
        # Expected: {"total": 4, "active": 3, "resolved": 1,
        #   "active_by_severity": {"low": 1, "medium": 1, "high": 1},
        #   "roads_affected": ["R1", "R4", "R6"]}
        # Actual: {"total": 4, "active": 3, "resolved": 1,
        #   "active_by_severity": {"low": 1, "medium": 1, "high": 1},
        #   "roads_affected": ["R1", "R4", "R6"]}
        result = incident_summary(data)
        self.assertEqual(
            result,
            {
                "total": 4,
                "active": 3,
                "resolved": 1,
                "active_by_severity": {"low": 1, "medium": 1, "high": 1},
                "roads_affected": ["R1", "R4", "R6"],
            },
        )


if __name__ == "__main__":
    unittest.main()

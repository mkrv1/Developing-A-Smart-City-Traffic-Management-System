"""Black-box testing, category partition.

Function: traffic_app.incidents.incident_priority
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/incident_priority. TSLgenerator turned it into
the 14 test frames in tsl/incident_priority.tsl. Each test below is one of
those frames with real values.
"""

import unittest

from testing_helpers import incident, record, sample
from traffic_app.incidents import incident_priority


class IncidentPriorityCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_resolved(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Test frame: 1 <single> Incident = resolved
        data = sample()
        # Expected: "none"
        # Actual: "none"
        result = incident_priority(data, "N3")
        self.assertEqual(result, "none")

    def test_frame_2_unknown(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Test frame: 2 <error> Incident = unknown
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Incident N9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            incident_priority(data, "N9")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_3_active_low_not_high_alone(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Test frame: 3 Incident = active, Severity = low, Latest traffic = not
        #   high, Other active incident = alone
        data = sample()
        # Expected: "low"
        # Actual: "low"
        result = incident_priority(data, "N4")
        self.assertEqual(result, "low")

    def test_frame_4_active_low_not_high_another(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Test frame: 4 Incident = active, Severity = low, Latest traffic = not
        #   high, Other active incident = another
        data = sample(traffic=[], incidents=[incident("N1"), incident("N2")])
        # Expected: "medium"
        # Actual: "medium"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "medium")

    def test_frame_5_active_low_high_traffic_alone(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Test frame: 5 Incident = active, Severity = low, Latest traffic =
        #   high traffic, Other active incident = alone
        data = sample(
            traffic=[record("R1", "high")], incidents=[incident("N1")]
        )
        # Expected: "medium"
        # Actual: "medium"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "medium")

    def test_frame_6_active_low_high_traffic_another(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Test frame: 6 Incident = active, Severity = low, Latest traffic =
        #   high traffic, Other active incident = another
        data = sample(
            traffic=[record("R1", "high")],
            incidents=[incident("N1"), incident("N2")],
        )
        # Expected: "high"
        # Actual: "high"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "high")

    def test_frame_7_active_medium_not_high_alone(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Test frame: 7 Incident = active, Severity = medium, Latest traffic =
        #   not high, Other active incident = alone
        data = sample()
        # Expected: "medium"
        # Actual: "medium"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "medium")

    def test_frame_8_active_medium_not_high_another(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Test frame: 8 Incident = active, Severity = medium, Latest traffic =
        #   not high, Other active incident = another
        data = sample(
            traffic=[],
            incidents=[incident("N1", severity="medium"), incident("N2")],
        )
        # Expected: "high"
        # Actual: "high"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "high")

    def test_frame_9_active_medium_high_traffic_alone(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Test frame: 9 Incident = active, Severity = medium, Latest traffic =
        #   high traffic, Other active incident = alone
        data = sample(
            traffic=[record("R1", "high")],
            incidents=[incident("N1", severity="medium")],
        )
        # Expected: "high"
        # Actual: "high"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "high")

    def test_frame_10_active_medium_high_traffic_another(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Test frame: 10 Incident = active, Severity = medium, Latest traffic =
        #   high traffic, Other active incident = another
        data = sample(
            traffic=[record("R1", "high")],
            incidents=[incident("N1", severity="medium"), incident("N2")],
        )
        # Expected: "critical"
        # Actual: "critical"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "critical")

    def test_frame_11_active_high_not_high_alone(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Test frame: 11 Incident = active, Severity = high, Latest traffic =
        #   not high, Other active incident = alone
        data = sample(traffic=[], incidents=[incident("N1", severity="high")])
        # Expected: "high"
        # Actual: "high"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "high")

    def test_frame_12_active_high_not_high_another(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Test frame: 12 Incident = active, Severity = high, Latest traffic =
        #   not high, Other active incident = another
        data = sample(
            traffic=[],
            incidents=[incident("N1", severity="high"), incident("N2")],
        )
        # Expected: "critical"
        # Actual: "critical"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "critical")

    def test_frame_13_active_high_high_traffic_alone(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Test frame: 13 Incident = active, Severity = high, Latest traffic =
        #   high traffic, Other active incident = alone
        data = sample()
        # Expected: "critical"
        # Actual: "critical"
        result = incident_priority(data, "N2")
        self.assertEqual(result, "critical")

    def test_frame_14_active_high_high_traffic_another(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Test frame: 14 Incident = active, Severity = high, Latest traffic =
        #   high traffic, Other active incident = another
        data = sample(
            traffic=[record("R1", "high")],
            incidents=[incident("N1", severity="high"), incident("N2")],
        )
        # Expected: "critical"
        # Actual: "critical"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "critical")


if __name__ == "__main__":
    unittest.main()

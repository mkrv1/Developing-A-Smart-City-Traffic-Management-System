"""Black-box testing, category partition.

Function: traffic_app.incidents.resolve_incident
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/resolve_incident. TSLgenerator turned it into the
4 test frames in tsl/resolve_incident.tsl. Each test below is one of those
frames with real values.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import resolve_incident


class ResolveIncidentCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_unknown(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Test frame: 1 <error> Incident = unknown
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Incident N9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            resolve_incident(data, "N9")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_already_resolved(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Test frame: 2 <error> State = already resolved
        data = sample()
        # Expected: ValueError containing "already resolved"
        # Actual: ValueError: Incident N3 is already resolved.
        with self.assertRaisesRegex(ValueError, "already resolved"):
            resolve_incident(data, "N3")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_3_existing_active_only_this_one(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Test frame: 3 Incident = existing, State = active, Stored incidents =
        #   only this one
        data = sample(incidents=[incident("N1")])
        # Expected: result["active"] is False
        # Actual: result["active"] is False
        result = resolve_incident(data, "N1")
        self.assertFalse(result["active"])
        self.assertEqual(len(data["incidents"]), 1)

    def test_frame_4_existing_active_several(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Test frame: 4 Incident = existing, State = active, Stored incidents =
        #   several
        data = sample()
        # Expected: result["active"] is False
        # Actual: result["active"] is False
        result = resolve_incident(data, "N1")
        self.assertFalse(result["active"])
        self.assertFalse(data["incidents"][0]["active"])


if __name__ == "__main__":
    unittest.main()

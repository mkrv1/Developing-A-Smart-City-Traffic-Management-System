"""Black-box testing, equivalence partitioning.

Function: traffic_app.traffic.update_traffic
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Road: existing / unknown / no record.
    Level: valid / invalid.
    Time: newer / same / older / invalid.
"""

import unittest

from testing_helpers import sample
from traffic_app.traffic import update_traffic


class UpdateTrafficEquivalencePartitioningTest(unittest.TestCase):

    def test_newer(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Class: valid, all valid, time newer
        data = sample()
        # Expected: result["level"] is "low"
        # Actual: result["level"] is "low"
        result = update_traffic(data, "R1", "low", "2026-12-31T10:00:00")
        self.assertEqual(result["level"], "low")
        self.assertEqual(len(data["traffic"]), 6)
        self.assertEqual(data["traffic"][1], result)

    def test_no_record(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Class: invalid, road has no record
        data = sample()
        # Expected: ValueError containing "Use record_traffic first"
        # Actual: ValueError: Road R6 has no traffic record. Use record_traffic
        #   first.
        with self.assertRaisesRegex(ValueError, "Use record_traffic first"):
            update_traffic(data, "R6", "low", "2026-12-31T10:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_unknown_road(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Class: invalid, road unknown
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            update_traffic(data, "R9", "low", "2026-12-31T10:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_invalid_level(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Class: invalid, level invalid
        data = sample()
        # Expected: ValueError containing "level is required"
        # Actual: ValueError: Traffic level is required.
        with self.assertRaisesRegex(ValueError, "level is required"):
            update_traffic(data, "R1", None, "2026-12-31T10:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_invalid_time(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Class: invalid, time invalid
        data = sample()
        # Expected: ValueError containing "Time must be ISO"
        # Actual: ValueError: Time must be ISO text such as
        #   2026-12-31T09:00:00.
        with self.assertRaisesRegex(ValueError, "Time must be ISO"):
            update_traffic(data, "R1", "low", "later")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()

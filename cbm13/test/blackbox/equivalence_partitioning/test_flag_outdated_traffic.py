"""Black-box testing, equivalence partitioning.

Function: traffic_app.traffic.flag_outdated_traffic
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Now: valid / invalid.
    Maximum age: valid / 0 / negative / not a number.
    Latest record: newer / exactly at the limit / older / none.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.traffic import flag_outdated_traffic


class FlagOutdatedTrafficEquivalencePartitioningTest(unittest.TestCase):

    def test_some_outdated(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Class: valid, some older than the limit
        data = sample()
        # Expected: ["R3", "R5"]
        # Actual: ["R3", "R5"]
        result = flag_outdated_traffic(data, "2026-12-31T10:00:00", 60)
        self.assertEqual(result, ["R3", "R5"])

    def test_no_data(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Class: valid, road with no data is not flagged
        data = sample(roads=[road("R7")])
        # Expected: []
        # Actual: []
        result = flag_outdated_traffic(data, "2027-12-31T10:00:00", 1)
        self.assertEqual(result, [])

    def test_invalid_now(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Class: invalid, now invalid
        data = sample()
        # Expected: ValueError containing "Time must be ISO"
        # Actual: ValueError: Time must be ISO text such as
        #   2026-12-31T09:00:00.
        with self.assertRaisesRegex(ValueError, "Time must be ISO"):
            flag_outdated_traffic(data, "now", 60)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_zero_age(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Class: invalid, maximum age 0
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Maximum age must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            flag_outdated_traffic(data, "2026-12-31T10:00:00", 0)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_negative_age(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Class: invalid, maximum age negative
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Maximum age must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            flag_outdated_traffic(data, "2026-12-31T10:00:00", -5)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_text_age(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Class: invalid, maximum age not a number
        data = sample()
        # Expected: ValueError containing "must be a number"
        # Actual: ValueError: Maximum age must be a number.
        with self.assertRaisesRegex(ValueError, "must be a number"):
            flag_outdated_traffic(data, "2026-12-31T10:00:00", "60")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()

"""White-box testing, branch testing.

Function: traffic_app.traffic.flag_outdated_traffic
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] now is not valid ISO text
    [2] max_age_minutes is not a number
    [3] max_age_minutes is not greater than 0
    [4] there is a road
    [5] the road has no record
    [6] the latest record is older than max_age_minutes

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F, 5T, 5F, 6T, 6F.
"""

import unittest

from testing_helpers import record, road, sample
from traffic_app.traffic import flag_outdated_traffic


class FlagOutdatedTrafficBranchTest(unittest.TestCase):

    def test_outdated(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # New branches: 1F, 2F, 3F, 4T, 5F, 6T
        data = sample(roads=[road("R1")], traffic=[record("R1", time="11:45")])
        # Expected: ["R1"]
        # Actual: ["R1"]
        result = flag_outdated_traffic(data, "2026-12-31T12:00:00", 10)
        self.assertEqual(result, ["R1"])

    def test_bad_now(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "Time must be ISO"
        # Actual: ValueError: Time must be ISO text such as
        #   2026-12-31T09:00:00.
        with self.assertRaisesRegex(ValueError, "Time must be ISO"):
            flag_outdated_traffic(data, None, 10)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_age_type(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # New branches: 2T
        data = sample()
        # Expected: ValueError containing "must be a number"
        # Actual: ValueError: Maximum age must be a number.
        with self.assertRaisesRegex(ValueError, "must be a number"):
            flag_outdated_traffic(data, "2026-12-31T12:00:00", True)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_age_range(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # New branches: 3T
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Maximum age must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            flag_outdated_traffic(data, "2026-12-31T12:00:00", -0.1)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_roads(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # New branches: 4F
        data = sample(roads=[])
        # Expected: []
        # Actual: []
        result = flag_outdated_traffic(data, "2026-12-31T12:00:00", 10)
        self.assertEqual(result, [])

    def test_no_data(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # New branches: 5T
        data = sample(roads=[road("R1")], traffic=[])
        # Expected: []
        # Actual: []
        result = flag_outdated_traffic(data, "2026-12-31T12:00:00", 10)
        self.assertEqual(result, [])

    def test_recent(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # New branches: 6F
        data = sample(roads=[road("R1")], traffic=[record("R1", time="11:55")])
        # Expected: []
        # Actual: []
        result = flag_outdated_traffic(data, "2026-12-31T12:00:00", 10)
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()

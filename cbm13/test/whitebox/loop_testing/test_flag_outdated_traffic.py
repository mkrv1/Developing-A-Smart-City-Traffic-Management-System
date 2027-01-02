"""White-box testing, loop testing.

Function: traffic_app.traffic.flag_outdated_traffic
Tool: unittest, coverage.py

Loop under test: for road in roads, n roads.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.traffic import flag_outdated_traffic


class FlagOutdatedTrafficLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Passes through the loop: 0
        data = sample(roads=[])
        # Expected: []
        # Actual: []
        result = flag_outdated_traffic(data, "2026-12-31T10:00:00", 60)
        self.assertEqual(result, [])

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Passes through the loop: 1
        data = sample(roads=[road("R3")])
        # Expected: ["R3"]
        # Actual: ["R3"]
        result = flag_outdated_traffic(data, "2026-12-31T10:00:00", 60)
        self.assertEqual(result, ["R3"])

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Passes through the loop: 2
        data = sample(roads=[road("R1"), road("R3")])
        # Expected: ["R3"]
        # Actual: ["R3"]
        result = flag_outdated_traffic(data, "2026-12-31T10:00:00", 60)
        self.assertEqual(result, ["R3"])

    def test_passes_many(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Passes through the loop: n = 7
        data = sample()
        # Expected: ["R3", "R5"]
        # Actual: ["R3", "R5"]
        result = flag_outdated_traffic(data, "2026-12-31T10:00:00", 60)
        self.assertEqual(result, ["R3", "R5"])


if __name__ == "__main__":
    unittest.main()

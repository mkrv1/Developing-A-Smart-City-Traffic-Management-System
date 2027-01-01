"""White-box testing, condition testing.

Function: traffic_app.traffic.get_road_traffic
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] record["road_id"] != road_id
    a=T: test_newest_last
    a=F: test_newest_last

Condition 2:
    [a] latest is None
    [b] record_time >= latest_time
    a=T b=T: impossible, latest_time is still None, so the times cannot be
        compared
    a=T b=F: impossible, latest_time is still None, so the times cannot be
        compared
    a=F b=T: test_newest_last
    a=F b=F: test_second_older

Condition 3 (in _require_road):
    [a] find_road(data, road_id) is None
    a=T: test_no_road
    a=F: test_newest_last
"""

import unittest

from testing_helpers import record, sample
from traffic_app.traffic import get_road_traffic


class GetRoadTrafficConditionTest(unittest.TestCase):

    def test_newest_last(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Conditions: 1: a=F; 1: a=T; 2: a=F b=T; 3: a=F
        data = sample()
        # Expected: result["level"] is "medium"
        # Actual: result["level"] is "medium"
        result = get_road_traffic(data, "R1")
        self.assertEqual(result["level"], "medium")

    def test_no_road(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Conditions: 3: a=T
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            get_road_traffic(data, "R8")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_second_older(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Conditions: 2: a=F b=F
        data = sample(
            traffic=[
                record("R1", "high", "09:01"),
                record("R1", "low", "09:00"),
            ]
        )
        # Expected: result["level"] is "high"
        # Actual: result["level"] is "high"
        result = get_road_traffic(data, "R1")
        self.assertEqual(result["level"], "high")


if __name__ == "__main__":
    unittest.main()

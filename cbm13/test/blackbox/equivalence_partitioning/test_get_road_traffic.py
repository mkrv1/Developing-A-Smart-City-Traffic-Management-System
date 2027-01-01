"""Black-box testing, equivalence partitioning.

Function: traffic_app.traffic.get_road_traffic
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Road: existing / unknown.
    Records for the road: none / one / several.
    Order: newest last / newest first / same time.
"""

import unittest

from testing_helpers import record, sample
from traffic_app.traffic import get_road_traffic


class GetRoadTrafficEquivalencePartitioningTest(unittest.TestCase):

    def test_one_record(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Class: valid, one record
        data = sample()
        # Expected: result["level"] is "low"
        # Actual: result["level"] is "low"
        result = get_road_traffic(data, "R2")
        self.assertEqual(result["level"], "low")

    def test_newest_last(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Class: valid, several, newest last
        data = sample()
        # Expected: result["level"] is "medium"
        # Actual: result["level"] is "medium"
        result = get_road_traffic(data, "R1")
        self.assertEqual(result["level"], "medium")

    def test_newest_first(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Class: valid, several, newest first
        data = sample(
            traffic=[
                record("R1", "high", "10:00"),
                record("R1", "low", "09:00"),
            ]
        )
        # Expected: result["level"] is "high"
        # Actual: result["level"] is "high"
        result = get_road_traffic(data, "R1")
        self.assertEqual(result["level"], "high")

    def test_same_time(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Class: valid, several, same time: last recorded wins
        data = sample(traffic=[record("R1", "high"), record("R1", "low")])
        # Expected: result["level"] is "low"
        # Actual: result["level"] is "low"
        result = get_road_traffic(data, "R1")
        self.assertEqual(result["level"], "low")

    def test_no_records(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Class: valid, none
        data = sample()
        # Expected: None
        # Actual: None
        result = get_road_traffic(data, "R6")
        self.assertIsNone(result)

    def test_unknown_road(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Class: invalid, road unknown
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            get_road_traffic(data, "R9")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()

"""Black-box testing, equivalence partitioning.

Function: traffic_app.traffic.congestion_summary
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Roads: none / some.
    High roads: none / fewer than half / exactly half / all.
    Roads with no data: none / some.
"""

import unittest

from testing_helpers import record, road, sample
from traffic_app.traffic import congestion_summary


class CongestionSummaryEquivalencePartitioningTest(unittest.TestCase):

    def test_sample_data(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Class: valid, fewer than half high, some with no data
        data = sample()
        # Expected: {"low": 2, "medium": 2, "high": 1, "no_data": 2, "status":
        #   "moderate"}
        # Actual: {"low": 2, "medium": 2, "high": 1, "no_data": 2, "status":
        #   "moderate"}
        result = congestion_summary(data)
        self.assertEqual(
            result,
            {
                "low": 2,
                "medium": 2,
                "high": 1,
                "no_data": 2,
                "status": "moderate",
            },
        )

    def test_no_roads(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Class: valid, no roads
        data = sample(roads=[])
        # Expected: {"low": 0, "medium": 0, "high": 0, "no_data": 0, "status":
        #   "no roads"}
        # Actual: {"low": 0, "medium": 0, "high": 0, "no_data": 0, "status":
        #   "no roads"}
        result = congestion_summary(data)
        self.assertEqual(
            result,
            {
                "low": 0,
                "medium": 0,
                "high": 0,
                "no_data": 0,
                "status": "no roads",
            },
        )

    def test_none_high(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Class: valid, no high roads
        data = sample(roads=[road("R1")], traffic=[record("R1", "medium")])
        # Expected: {"low": 0, "medium": 1, "high": 0, "no_data": 0, "status":
        #   "light"}
        # Actual: {"low": 0, "medium": 1, "high": 0, "no_data": 0, "status":
        #   "light"}
        result = congestion_summary(data)
        self.assertEqual(
            result,
            {
                "low": 0,
                "medium": 1,
                "high": 0,
                "no_data": 0,
                "status": "light",
            },
        )


if __name__ == "__main__":
    unittest.main()

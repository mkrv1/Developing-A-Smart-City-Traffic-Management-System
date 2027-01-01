"""Black-box testing, category partition.

Function: traffic_app.traffic.congestion_summary
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/congestion_summary. TSLgenerator turned it into
the 7 test frames in tsl/congestion_summary.tsl. Each test below is one of
those frames with real values.
"""

import unittest

from testing_helpers import record, road, sample
from traffic_app.traffic import congestion_summary


class CongestionSummaryCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_none(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Test frame: 1 <single> Roads = none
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

    def test_frame_2_some_no_high_all_have_data(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Test frame: 2 Roads = some, High roads = no high, Roads without data
        #   = all have data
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

    def test_frame_3_some_no_high_some_have_no_data(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Test frame: 3 Roads = some, High roads = no high, Roads without data
        #   = some have no data
        data = sample(
            roads=[road("R1"), road("R2")], traffic=[record("R1", "low")]
        )
        # Expected: {"low": 1, "medium": 0, "high": 0, "no_data": 1, "status":
        #   "light"}
        # Actual: {"low": 1, "medium": 0, "high": 0, "no_data": 1, "status":
        #   "light"}
        result = congestion_summary(data)
        self.assertEqual(
            result,
            {
                "low": 1,
                "medium": 0,
                "high": 0,
                "no_data": 1,
                "status": "light",
            },
        )

    def test_frame_4_some_under_half_high_all_have_data(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Test frame: 4 Roads = some, High roads = under half high, Roads
        #   without data = all have data
        data = sample(
            roads=[road("R1"), road("R2"), road("R3")],
            traffic=[record("R1", "high"), record("R2"), record("R3")],
        )
        # Expected: {"low": 2, "medium": 0, "high": 1, "no_data": 0, "status":
        #   "moderate"}
        # Actual: {"low": 2, "medium": 0, "high": 1, "no_data": 0, "status":
        #   "moderate"}
        result = congestion_summary(data)
        self.assertEqual(
            result,
            {
                "low": 2,
                "medium": 0,
                "high": 1,
                "no_data": 0,
                "status": "moderate",
            },
        )

    def test_frame_5_some_under_half_high_some_have_no_data(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Test frame: 5 Roads = some, High roads = under half high, Roads
        #   without data = some have no data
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

    def test_frame_6_some_half_or_more_high_all_have_data(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Test frame: 6 Roads = some, High roads = half or more high, Roads
        #   without data = all have data
        data = sample(
            roads=[road("R1"), road("R2")],
            traffic=[record("R1", "high"), record("R2")],
        )
        # Expected: {"low": 1, "medium": 0, "high": 1, "no_data": 0, "status":
        #   "heavy"}
        # Actual: {"low": 1, "medium": 0, "high": 1, "no_data": 0, "status":
        #   "heavy"}
        result = congestion_summary(data)
        self.assertEqual(
            result,
            {
                "low": 1,
                "medium": 0,
                "high": 1,
                "no_data": 0,
                "status": "heavy",
            },
        )

    def test_frame_7_some_half_or_more_high_some_have_no_data(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Test frame: 7 Roads = some, High roads = half or more high, Roads
        #   without data = some have no data
        data = sample(
            roads=[road("R1"), road("R2")], traffic=[record("R1", "high")]
        )
        # Expected: {"low": 0, "medium": 0, "high": 1, "no_data": 1, "status":
        #   "heavy"}
        # Actual: {"low": 0, "medium": 0, "high": 1, "no_data": 1, "status":
        #   "heavy"}
        result = congestion_summary(data)
        self.assertEqual(
            result,
            {
                "low": 0,
                "medium": 0,
                "high": 1,
                "no_data": 1,
                "status": "heavy",
            },
        )


if __name__ == "__main__":
    unittest.main()

"""Black-box testing, category partition.

Function: traffic_app.menu.run_choice
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/run_choice. TSLgenerator turned it into the 8
test frames in tsl/run_choice.tsl. Each test below is one of those frames with
real values.
"""

import unittest

from testing_helpers import run_unfinished, sample, with_input
from traffic_app.menu import run_choice


class RunChoiceCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_exit(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Test frame: 1 <single> Choice = exit
        data = sample()
        # Expected: "Goodbye."
        # Actual: "Goodbye."
        result = run_choice(data, 5)
        self.assertEqual(result, "Goodbye.")

    def test_frame_2_not_an_option(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Test frame: 2 <error> Choice = not an option
        data = sample()
        # Expected: ValueError containing "6 is not an option"
        # Actual: ValueError: 6 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "6 is not an option"):
            run_choice(data, 6)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_3_rejected(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Test frame: 3 <error> Typed values = rejected
        data = sample()
        # Expected: ValueError containing "Road R9 does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "Road R9 does not exist"):
            with_input(
                ["R9", "low", "2026-12-31T10:00:00"], run_choice, data, 1
            )
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_4_unfinished(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Test frame: 4 <single> Feature = unfinished
        data = sample()
        # Expected: "View congestion summary is not available yet."
        # Actual: "View congestion summary is not available yet."
        result = run_unfinished(data, 3)
        self.assertEqual(
            result, "View congestion summary is not available yet."
        )

    def test_frame_5_traffic_update_accepted_finished(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Test frame: 5 Choice = traffic update, Typed values = accepted,
        #   Feature = finished
        data = sample()
        # Expected: "Recorded high traffic on R6 at 2026-12-31T10:00:00."
        # Actual: "Recorded high traffic on R6 at 2026-12-31T10:00:00."
        result = with_input(
            ["R6", "High", "2026-12-31T10:00:00"], run_choice, data, 1
        )
        self.assertEqual(
            result, "Recorded high traffic on R6 at 2026-12-31T10:00:00."
        )
        self.assertEqual(len(data["traffic"]), 7)

    def test_frame_6_report_incident_accepted_finished(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Test frame: 6 Choice = report incident, Typed values = accepted,
        #   Feature = finished
        data = sample()
        # Expected: "Reported incident N5 on R3. Priority: high."
        # Actual: "Reported incident N5 on R3. Priority: high."
        result = with_input(
            ["N5", "R3", "Burst water main", "HIGH"], run_choice, data, 2
        )
        self.assertEqual(result, "Reported incident N5 on R3. Priority: high.")
        self.assertEqual(data["incidents"][-1]["severity"], "high")

    def test_frame_7_congestion_summary_accepted_finished(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Test frame: 7 Choice = congestion summary, Typed values = accepted,
        #   Feature = finished
        data = sample()
        # Expected: "City traffic: moderate. Low 2, medium 2, high 1, no data
        #   2."
        # Actual: "City traffic: moderate. Low 2, medium 2, high 1, no data 2."
        result = run_choice(data, 3)
        self.assertEqual(
            result,
            "City traffic: moderate. Low 2, medium 2, high 1, no data 2.",
        )

    def test_frame_8_suggest_route_accepted_finished(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Test frame: 8 Choice = suggest route, Typed values = accepted,
        #   Feature = finished
        data = sample()
        # Expected: "Best route: R1 > R2 (score 3.6). Alternative: R3 (score
        #   3.75)."
        # Actual: "Best route: R1 > R2 (score 3.6). Alternative: R3 (score
        #   3.75)."
        result = with_input(["I1", "I3"], run_choice, data, 4)
        self.assertEqual(
            result,
            "Best route: R1 > R2 (score 3.6). Alternative: R3 (score 3.75).",
        )


if __name__ == "__main__":
    unittest.main()

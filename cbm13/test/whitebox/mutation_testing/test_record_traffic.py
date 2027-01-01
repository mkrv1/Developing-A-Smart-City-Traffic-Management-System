"""White-box testing, mutation testing.

Function: traffic_app.traffic.record_traffic
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 2, killed: 2, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 2 / 2 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import sample
from traffic_app.traffic import _parse_time, record_traffic


MUTANTS = {
    "M1": Mutant(
        "SVR",
        record_traffic,
        "level = validate_level(level)",
        "level = validate_level(road_id)",
    ),
    "M2": Mutant(
        "ROR",
        _parse_time,
        "if moment.tzinfo is not None:",
        "if moment.tzinfo is None:",
    ),
}


class RecordTrafficMutationTest(unittest.TestCase):

    def test_zone(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Kills: M1 (SVR), M2 (ROR)
        data = sample()
        # Expected: ValueError containing "time zone"
        # Actual: ValueError: Time must not include a time zone.
        with self.assertRaisesRegex(ValueError, "time zone"):
            record_traffic(data, "R3", "low", "2026-12-31T11:00:00+00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M1", "M2"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: record_traffic(
                    sample(), "R3", "low", "2026-12-31T11:00:00+00:00"
                ),
            ),
            [],
        )

    def test_recorded(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Kills: M1 (SVR), M2 (ROR)
        data = sample()
        # Expected: result["road_id"] is "R3"
        # Actual: result["road_id"] is "R3"
        result = record_traffic(data, "R3", "low", "2026-12-31T11:00:00")
        self.assertEqual(result["road_id"], "R3")
        self.assertEqual(len(data["traffic"]), 7)
        mutants = {name: MUTANTS[name] for name in ["M1", "M2"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: record_traffic(
                    sample(), "R3", "low", "2026-12-31T11:00:00"
                ),
            ),
            [],
        )

    def test_bad_time(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Kills: M1 (SVR)
        data = sample()
        # Expected: ValueError containing "Time must be ISO"
        # Actual: ValueError: Time must be ISO text such as
        #   2026-12-31T09:00:00.
        with self.assertRaisesRegex(ValueError, "Time must be ISO"):
            record_traffic(data, "R3", "low", "")
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M1"]}
        self.assertEqual(
            survivors(
                mutants, lambda: record_traffic(sample(), "R3", "low", "")
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

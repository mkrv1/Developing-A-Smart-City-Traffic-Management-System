"""White-box testing, mutation testing.

Function: traffic_app.traffic.update_traffic
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 5, killed: 5, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 5 / 5 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import sample
from traffic_app.traffic import update_traffic


MUTANTS = {
    "M1": Mutant(
        "SVR",
        update_traffic,
        'latest["level"] = level',
        'latest["level"] = road_id',
    ),
    "M2": Mutant(
        "ROR", update_traffic, "if latest is None:", "if latest is not None:"
    ),
    "M3": Mutant(
        "SVR",
        update_traffic,
        "level = validate_level(level)",
        "level = validate_level(road_id)",
    ),
    "M4": Mutant(
        "ROR",
        update_traffic,
        'if _parse_time(updated_at) < _parse_time(latest["updated_at"]):',
        'if _parse_time(updated_at) <= _parse_time(latest["updated_at"]):',
    ),
    "M5": Mutant(
        "ROR",
        update_traffic,
        'if _parse_time(updated_at) < _parse_time(latest["updated_at"]):',
        'if _parse_time(updated_at) > _parse_time(latest["updated_at"]):',
    ),
}


class UpdateTrafficMutationTest(unittest.TestCase):

    def test_updated(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Kills: M1 (SVR), M2 (ROR), M3 (SVR), M5 (ROR)
        data = sample()
        # Expected: result["level"] is "high"
        # Actual: result["level"] is "high"
        result = update_traffic(data, "R2", "high", "2026-12-31T12:00:00")
        self.assertEqual(result["level"], "high")
        self.assertEqual(
            data["traffic"][2]["updated_at"], "2026-12-31T12:00:00"
        )
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M3", "M5"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: update_traffic(
                    sample(), "R2", "high", "2026-12-31T12:00:00"
                ),
            ),
            [],
        )

    def test_same_time(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Kills: M4 (ROR)
        data = sample()
        # Expected: result["level"] is "high"
        # Actual: result["level"] is "high"
        result = update_traffic(data, "R1", "high", "2026-12-31T09:30:00")
        self.assertEqual(result["level"], "high")
        mutants = {name: MUTANTS[name] for name in ["M4"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: update_traffic(
                    sample(), "R1", "high", "2026-12-31T09:30:00"
                ),
            ),
            [],
        )

    def test_no_record(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Kills: M2 (ROR)
        data = sample(traffic=[])
        # Expected: ValueError containing "Use record_traffic first"
        # Actual: ValueError: Road R1 has no traffic record. Use record_traffic
        #   first.
        with self.assertRaisesRegex(ValueError, "Use record_traffic first"):
            update_traffic(data, "R1", "low", "2026-12-31T12:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample(traffic=[]))
        mutants = {name: MUTANTS[name] for name in ["M2"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: update_traffic(
                    sample(traffic=[]), "R1", "low", "2026-12-31T12:00:00"
                ),
            ),
            [],
        )

    def test_older(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Kills: M2 (ROR), M3 (SVR), M5 (ROR)
        data = sample()
        # Expected: ValueError containing "older than the latest"
        # Actual: ValueError: The new time is older than the latest record.
        with self.assertRaisesRegex(ValueError, "older than the latest"):
            update_traffic(data, "R2", "high", "2026-12-30T12:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M2", "M3", "M5"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: update_traffic(
                    sample(), "R2", "high", "2026-12-30T12:00:00"
                ),
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

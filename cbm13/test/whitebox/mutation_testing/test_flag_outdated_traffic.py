"""White-box testing, mutation testing.

Function: traffic_app.traffic.flag_outdated_traffic
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 11, killed: 10, equivalent: 1. Mutation score = killed / (mutants -
equivalent) = 10 / 10 = 100%.

Equivalent mutants, which no test can kill:
    M10: a maximum age of 0 or less is rejected before this line.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import road, sample
from traffic_app.traffic import flag_outdated_traffic


MUTANTS = {
    "M1": Mutant(
        "UOI",
        flag_outdated_traffic,
        "if not max_age_minutes > 0:",
        "if max_age_minutes > 0:",
    ),
    "M2": Mutant(
        "COR",
        flag_outdated_traffic,
        "if not isinstance(max_age_minutes, (int, float)) or isinstance(",
        "if not isinstance(max_age_minutes, (int, float)) and isinstance(",
    ),
    "M3": Mutant(
        "ROR",
        flag_outdated_traffic,
        "if not max_age_minutes > 0:",
        "if not max_age_minutes >= 0:",
    ),
    "M4": Mutant(
        "ROR",
        flag_outdated_traffic,
        "if not max_age_minutes > 0:",
        "if not max_age_minutes < 0:",
    ),
    "M5": Mutant(
        "ABS",
        flag_outdated_traffic,
        "if not max_age_minutes > 0:",
        "if not abs(max_age_minutes) > 0:",
    ),
    "M6": Mutant(
        "ROR",
        flag_outdated_traffic,
        "if latest is None:",
        "if latest is not None:",
    ),
    "M7": Mutant(
        "AOR",
        flag_outdated_traffic,
        'age = current_time - _parse_time(latest["updated_at"])',
        'age = current_time + _parse_time(latest["updated_at"])',
    ),
    "M8": Mutant(
        "ROR",
        flag_outdated_traffic,
        "if age.total_seconds() / 60 > max_age_minutes:",
        "if age.total_seconds() / 60 >= max_age_minutes:",
    ),
    "M9": Mutant(
        "ROR",
        flag_outdated_traffic,
        "if age.total_seconds() / 60 > max_age_minutes:",
        "if age.total_seconds() / 60 < max_age_minutes:",
    ),
    "M10": Mutant(
        "ABS",
        flag_outdated_traffic,
        "if age.total_seconds() / 60 > max_age_minutes:",
        "if age.total_seconds() / 60 > abs(max_age_minutes):",
    ),
    "M11": Mutant(
        "AOR",
        flag_outdated_traffic,
        "if age.total_seconds() / 60 > max_age_minutes:",
        "if age.total_seconds() * 60 > max_age_minutes:",
    ),
}


class FlagOutdatedTrafficMutationTest(unittest.TestCase):

    def test_some_outdated(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Kills: M1 (UOI), M4 (ROR), M6 (ROR), M7 (AOR), M9 (ROR), M11 (AOR)
        data = sample()
        # Expected: ["R3", "R5"]
        # Actual: ["R3", "R5"]
        result = flag_outdated_traffic(data, "2026-12-31T10:00:00", 60)
        self.assertEqual(result, ["R3", "R5"])
        mutants = {
            name: MUTANTS[name]
            for name in ["M1", "M4", "M6", "M7", "M9", "M11"]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: flag_outdated_traffic(
                    sample(), "2026-12-31T10:00:00", 60
                ),
            ),
            [],
        )

    def test_age_type(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Kills: M2 (COR)
        data = sample()
        # Expected: ValueError containing "must be a number"
        # Actual: ValueError: Maximum age must be a number.
        with self.assertRaisesRegex(ValueError, "must be a number"):
            flag_outdated_traffic(data, "2026-12-31T12:00:00", True)
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M2"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: flag_outdated_traffic(
                    sample(), "2026-12-31T12:00:00", True
                ),
            ),
            [],
        )

    def test_age_range(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Kills: M5 (ABS)
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Maximum age must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            flag_outdated_traffic(data, "2026-12-31T12:00:00", -0.1)
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M5"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: flag_outdated_traffic(
                    sample(), "2026-12-31T12:00:00", -0.1
                ),
            ),
            [],
        )

    def test_at_limit(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Kills: M8 (ROR)
        data = sample(roads=[road("R1")])
        # Expected: []
        # Actual: []
        result = flag_outdated_traffic(data, "2026-12-31T10:00:00", 30)
        self.assertEqual(result, [])
        mutants = {name: MUTANTS[name] for name in ["M8"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: flag_outdated_traffic(
                    sample(roads=[road("R1")]), "2026-12-31T10:00:00", 30
                ),
            ),
            [],
        )

    def test_zero_age(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Kills: M3 (ROR)
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Maximum age must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            flag_outdated_traffic(data, "2026-12-31T10:00:00", 0)
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M3"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: flag_outdated_traffic(
                    sample(), "2026-12-31T10:00:00", 0
                ),
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

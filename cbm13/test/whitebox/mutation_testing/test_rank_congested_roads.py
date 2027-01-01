"""White-box testing, mutation testing.

Function: traffic_app.traffic.rank_congested_roads
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 5, killed: 5, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 5 / 5 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import record, road, sample
from traffic_app.traffic import rank_congested_roads


MUTANTS = {
    "M1": Mutant(
        "ROR",
        rank_congested_roads,
        "if limit is not None:",
        "if limit is None:",
    ),
    "M2": Mutant(
        "COR",
        rank_congested_roads,
        "if not isinstance(limit, int) or isinstance(limit, bool):",
        "if not isinstance(limit, int) and isinstance(limit, bool):",
    ),
    "M3": Mutant(
        "ROR", rank_congested_roads, "if limit <= 0:", "if limit < 0:"
    ),
    "M4": Mutant(
        "ROR", rank_congested_roads, "if limit <= 0:", "if limit > 0:"
    ),
    "M5": Mutant(
        "ABS", rank_congested_roads, "if limit <= 0:", "if abs(limit) <= 0:"
    ),
}


class RankCongestedRoadsMutationTest(unittest.TestCase):

    def test_too_small(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Kills: M1 (ROR), M4 (ROR), M5 (ABS)
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Limit must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            rank_congested_roads(data, -5)
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M1", "M4", "M5"]}
        self.assertEqual(
            survivors(mutants, lambda: rank_congested_roads(sample(), -5)), []
        )

    def test_not_whole(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Kills: M2 (COR)
        data = sample()
        # Expected: ValueError containing "whole number"
        # Actual: ValueError: Limit must be a whole number.
        with self.assertRaisesRegex(ValueError, "whole number"):
            rank_congested_roads(data, "3")
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M2"]}
        self.assertEqual(
            survivors(mutants, lambda: rank_congested_roads(sample(), "3")), []
        )

    def test_limit_zero(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Kills: M3 (ROR)
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Limit must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            rank_congested_roads(data, 0)
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M3"]}
        self.assertEqual(
            survivors(mutants, lambda: rank_congested_roads(sample(), 0)), []
        )

    def test_no_limit(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Kills: M1 (ROR)
        data = sample(
            roads=[road("R2"), road("R1")],
            traffic=[record("R2")],
            incidents=[],
        )
        # Expected: [item["road_id"] for item in result] is ["R2", "R1"]
        # Actual: [item["road_id"] for item in result] is ["R2", "R1"]
        result = rank_congested_roads(data)
        self.assertEqual([item["road_id"] for item in result], ["R2", "R1"])
        mutants = {name: MUTANTS[name] for name in ["M1"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: rank_congested_roads(
                    sample(
                        roads=[road("R2"), road("R1")],
                        traffic=[record("R2")],
                        incidents=[],
                    )
                ),
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

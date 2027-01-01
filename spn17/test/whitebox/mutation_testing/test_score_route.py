"""White-box testing, mutation testing.

Function: traffic_app.routes.score_route
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 9, killed: 9, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 9 / 9 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import incident, sample
from traffic_app.routes import score_route


MUTANTS = {
    "M1": Mutant("UOI", score_route, "if not road_ids:", "if road_ids:"),
    "M2": Mutant(
        "AOR",
        score_route,
        'total += road["distance"] * factor + penalty',
        'total -= road["distance"] * factor + penalty',
    ),
    "M3": Mutant(
        "ROR", score_route, "if road is None:", "if road is not None:"
    ),
    "M4": Mutant(
        "COR",
        score_route,
        "if previous is not None and not {",
        "if previous is not None or not {",
    ),
    "M5": Mutant(
        "ROR", score_route, "if penalty is None:", "if penalty is not None:"
    ),
    "M6": Mutant(
        "ROR", score_route, "if latest is None:", "if latest is not None:"
    ),
    "M7": Mutant(
        "AOR",
        score_route,
        'total += road["distance"] * factor + penalty',
        'total += road["distance"] * factor - penalty',
    ),
    "M8": Mutant(
        "ROR",
        score_route,
        "if previous is not None and not {",
        "if previous is None and not {",
    ),
    "M9": Mutant(
        "AOR",
        score_route,
        'total += road["distance"] * factor + penalty',
        'total += road["distance"] / factor + penalty',
    ),
}


class ScoreRouteMutationTest(unittest.TestCase):

    def test_medium_and_penalty(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Kills: M1 (UOI), M2 (AOR), M3 (ROR), M4 (COR), M5 (ROR), M6 (ROR), M7
        #   (AOR), M8 (ROR), M9 (AOR)
        data = sample()
        # Expected: 2.8
        # Actual: 2.8
        result = score_route(data, ["R1"])
        self.assertEqual(result, 2.8)
        mutants = {
            name: MUTANTS[name]
            for name in ["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9"]
        }
        self.assertEqual(
            survivors(mutants, lambda: score_route(sample(), ["R1"])), []
        )

    def test_no_data_second_missing(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Kills: M1 (UOI), M3 (ROR), M4 (COR), M5 (ROR), M6 (ROR), M8 (ROR)
        data = sample()
        # Expected: ValueError containing "R8 does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "R8 does not exist"):
            score_route(data, ["R7", "R8"])
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {
            name: MUTANTS[name]
            for name in ["M1", "M3", "M4", "M5", "M6", "M8"]
        }
        self.assertEqual(
            survivors(mutants, lambda: score_route(sample(), ["R7", "R8"])), []
        )

    def test_empty(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Kills: M1 (UOI)
        data = sample()
        # Expected: ValueError containing "at least one road"
        # Actual: ValueError: A route needs at least one road.
        with self.assertRaisesRegex(ValueError, "at least one road"):
            score_route(data, ())
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M1"]}
        self.assertEqual(
            survivors(mutants, lambda: score_route(sample(), ())), []
        )

    def test_blocked(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Kills: M1 (UOI), M3 (ROR), M4 (COR), M5 (ROR), M8 (ROR)
        data = sample(incidents=[incident("N1", "R2", "high")])
        # Expected: ValueError containing "blocked by an incident"
        # Actual: ValueError: Road R2 is blocked by an incident.
        with self.assertRaisesRegex(ValueError, "blocked by an incident"):
            score_route(data, ["R2"])
        # Nothing was changed.
        self.assertEqual(
            data, sample(incidents=[incident("N1", "R2", "high")])
        )
        mutants = {
            name: MUTANTS[name] for name in ["M1", "M3", "M4", "M5", "M8"]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: score_route(
                    sample(incidents=[incident("N1", "R2", "high")]), ["R2"]
                ),
            ),
            [],
        )

    def test_not_joined(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Kills: M1 (UOI), M3 (ROR), M4 (COR), M5 (ROR), M8 (ROR)
        data = sample()
        # Expected: ValueError containing "do not connect"
        # Actual: ValueError: Roads R2 and R6 do not connect.
        with self.assertRaisesRegex(ValueError, "do not connect"):
            score_route(data, ["R2", "R6"])
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {
            name: MUTANTS[name] for name in ["M1", "M3", "M4", "M5", "M8"]
        }
        self.assertEqual(
            survivors(mutants, lambda: score_route(sample(), ["R2", "R6"])), []
        )


if __name__ == "__main__":
    unittest.main()

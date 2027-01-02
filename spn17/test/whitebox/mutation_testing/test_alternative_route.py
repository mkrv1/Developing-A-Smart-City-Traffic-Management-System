"""White-box testing, mutation testing.

Function: traffic_app.routes.alternative_route
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 4, killed: 4, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 4 / 4 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import road, sample
from traffic_app.routes import alternative_route


MUTANTS = {
    "M1": Mutant(
        "SVR",
        alternative_route,
        "ranked = _rank_routes(data, start, end)",
        "ranked = _rank_routes(data, end, end)",
    ),
    "M2": Mutant(
        "SVR",
        alternative_route,
        "ranked = _rank_routes(data, start, end)",
        "ranked = _rank_routes(data, start, start)",
    ),
    "M3": Mutant(
        "ROR", alternative_route, "if len(ranked) < 2:", "if len(ranked) <= 2:"
    ),
    "M4": Mutant(
        "ROR", alternative_route, "if len(ranked) < 2:", "if len(ranked) > 2:"
    ),
}


class AlternativeRouteMutationTest(unittest.TestCase):

    def test_too_few(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Kills: M1 (SVR), M2 (SVR), M4 (ROR)
        data = sample(roads=[road("R1", "I1", "I3")])
        # Expected: None
        # Actual: None
        result = alternative_route(data, "I1", "I3")
        self.assertIsNone(result)
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M4"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: alternative_route(
                    sample(roads=[road("R1", "I1", "I3")]), "I1", "I3"
                ),
            ),
            [],
        )

    def test_found(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Kills: M3 (ROR)
        data = sample(
            roads=[road("R1", distance=3), road("R2", distance=2)],
            traffic=[],
            incidents=[],
        )
        # Expected: {"roads": ["R1"], "score": 3.0}
        # Actual: {"roads": ["R1"], "score": 3.0}
        result = alternative_route(data, "I1", "I2")
        self.assertEqual(result, {"roads": ["R1"], "score": 3.0})
        mutants = {name: MUTANTS[name] for name in ["M3"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: alternative_route(
                    sample(
                        roads=[road("R1", distance=3), road("R2", distance=2)],
                        traffic=[],
                        incidents=[],
                    ),
                    "I1",
                    "I2",
                ),
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

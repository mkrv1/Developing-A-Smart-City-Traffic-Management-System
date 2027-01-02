"""White-box testing, mutation testing.

Function: traffic_app.routes.best_route
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 5, killed: 5, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 5 / 5 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import road, sample
from traffic_app.routes import _rank_routes, best_route


MUTANTS = {
    "M1": Mutant("UOI", best_route, "if not ranked:", "if ranked:"),
    "M2": Mutant(
        "SVR",
        best_route,
        "ranked = _rank_routes(data, start, end)",
        "ranked = _rank_routes(data, end, end)",
    ),
    "M3": Mutant(
        "SVR",
        best_route,
        "ranked = _rank_routes(data, start, end)",
        "ranked = _rank_routes(data, start, start)",
    ),
    "M4": Mutant(
        "SVR",
        _rank_routes,
        "for route in find_routes(data, start, end)",
        "for route in find_routes(data, end, end)",
    ),
    "M5": Mutant(
        "SVR",
        _rank_routes,
        "for route in find_routes(data, start, end)",
        "for route in find_routes(data, start, start)",
    ),
}


class BestRouteMutationTest(unittest.TestCase):

    def test_no_route(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Kills: M1 (UOI), M2 (SVR), M3 (SVR), M4 (SVR), M5 (SVR)
        data = sample(roads=[])
        # Expected: None
        # Actual: None
        result = best_route(data, "I1", "I2")
        self.assertIsNone(result)
        mutants = {
            name: MUTANTS[name] for name in ["M1", "M2", "M3", "M4", "M5"]
        }
        self.assertEqual(
            survivors(
                mutants, lambda: best_route(sample(roads=[]), "I1", "I2")
            ),
            [],
        )

    def test_found(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Kills: M1 (UOI), M2 (SVR), M3 (SVR), M4 (SVR), M5 (SVR)
        data = sample(roads=[road("R1")], traffic=[], incidents=[])
        # Expected: {"roads": ["R1"], "score": 1.0}
        # Actual: {"roads": ["R1"], "score": 1.0}
        result = best_route(data, "I1", "I2")
        self.assertEqual(result, {"roads": ["R1"], "score": 1.0})
        mutants = {
            name: MUTANTS[name] for name in ["M1", "M2", "M3", "M4", "M5"]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: best_route(
                    sample(roads=[road("R1")], traffic=[], incidents=[]),
                    "I1",
                    "I2",
                ),
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

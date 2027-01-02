"""White-box testing, mutation testing.

Function: traffic_app.routes.explain_no_route
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 10, killed: 10, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 10 / 10 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import incident, road, sample
from traffic_app.routes import explain_no_route


MUTANTS = {
    "M1": Mutant(
        "UOI",
        explain_no_route,
        "if not find_routes(dict(data, incidents=[]), start, end):",
        "if find_routes(dict(data, incidents=[]), start, end):",
    ),
    "M2": Mutant(
        "UOI",
        explain_no_route,
        "if not find_routes(data, start, end):",
        "if find_routes(data, start, end):",
    ),
    "M3": Mutant(
        "ROR", explain_no_route, "if start == end:", "if start != end:"
    ),
    "M4": Mutant(
        "SVR", explain_no_route, "if start == end:", "if end == end:"
    ),
    "M5": Mutant(
        "SVR", explain_no_route, "if start == end:", "if start == start:"
    ),
    "M6": Mutant(
        "ROR",
        explain_no_route,
        "if place not in road_map:",
        "if place in road_map:",
    ),
    "M7": Mutant(
        "SVR",
        explain_no_route,
        "if not find_routes(dict(data, incidents=[]), start, end):",
        "if not find_routes(dict(data, incidents=[]), end, end):",
    ),
    "M8": Mutant(
        "SVR",
        explain_no_route,
        "if not find_routes(dict(data, incidents=[]), start, end):",
        "if not find_routes(dict(data, incidents=[]), start, start):",
    ),
    "M9": Mutant(
        "SVR",
        explain_no_route,
        "if not find_routes(data, start, end):",
        "if not find_routes(data, end, end):",
    ),
    "M10": Mutant(
        "SVR",
        explain_no_route,
        "if not find_routes(data, start, end):",
        "if not find_routes(data, start, start):",
    ),
}


class ExplainNoRouteMutationTest(unittest.TestCase):

    def test_blocked(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Kills: M1 (UOI), M2 (UOI), M3 (ROR), M4 (SVR), M5 (SVR), M6 (ROR), M7
        #   (SVR), M8 (SVR), M9 (SVR), M10 (SVR)
        data = sample(
            roads=[road("R1")], incidents=[incident("N1", severity="high")]
        )
        # Expected: "All routes are blocked by incidents."
        # Actual: "All routes are blocked by incidents."
        result = explain_no_route(data, "I1", "I2")
        self.assertEqual(result, "All routes are blocked by incidents.")
        mutants = {
            name: MUTANTS[name]
            for name in [
                "M1",
                "M2",
                "M3",
                "M4",
                "M5",
                "M6",
                "M7",
                "M8",
                "M9",
                "M10",
            ]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: explain_no_route(
                    sample(
                        roads=[road("R1")],
                        incidents=[incident("N1", severity="high")],
                    ),
                    "I1",
                    "I2",
                ),
            ),
            [],
        )

    def test_no_start(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Kills: M6 (ROR)
        data = sample()
        # Expected: "Unknown intersection: X."
        # Actual: "Unknown intersection: X."
        result = explain_no_route(data, "X", "I1")
        self.assertEqual(result, "Unknown intersection: X.")
        mutants = {name: MUTANTS[name] for name in ["M6"]}
        self.assertEqual(
            survivors(mutants, lambda: explain_no_route(sample(), "X", "I1")),
            [],
        )

    def test_same(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Kills: M3 (ROR), M6 (ROR)
        data = sample()
        # Expected: "Start and end are the same."
        # Actual: "Start and end are the same."
        result = explain_no_route(data, "I3", "I3")
        self.assertEqual(result, "Start and end are the same.")
        mutants = {name: MUTANTS[name] for name in ["M3", "M6"]}
        self.assertEqual(
            survivors(mutants, lambda: explain_no_route(sample(), "I3", "I3")),
            [],
        )

    def test_no_roads(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Kills: M1 (UOI), M3 (ROR), M4 (SVR), M5 (SVR), M6 (ROR), M7 (SVR), M8
        #   (SVR)
        data = sample(roads=[])
        # Expected: "No roads connect I1 and I2."
        # Actual: "No roads connect I1 and I2."
        result = explain_no_route(data, "I1", "I2")
        self.assertEqual(result, "No roads connect I1 and I2.")
        mutants = {
            name: MUTANTS[name]
            for name in ["M1", "M3", "M4", "M5", "M6", "M7", "M8"]
        }
        self.assertEqual(
            survivors(
                mutants, lambda: explain_no_route(sample(roads=[]), "I1", "I2")
            ),
            [],
        )

    def test_open(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Kills: M1 (UOI), M2 (UOI), M3 (ROR), M4 (SVR), M5 (SVR), M6 (ROR), M7
        #   (SVR), M8 (SVR), M9 (SVR), M10 (SVR)
        data = sample(roads=[road("R1")], incidents=[])
        # Expected: "A route is available."
        # Actual: "A route is available."
        result = explain_no_route(data, "I1", "I2")
        self.assertEqual(result, "A route is available.")
        mutants = {
            name: MUTANTS[name]
            for name in [
                "M1",
                "M2",
                "M3",
                "M4",
                "M5",
                "M6",
                "M7",
                "M8",
                "M9",
                "M10",
            ]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: explain_no_route(
                    sample(roads=[road("R1")], incidents=[]), "I1", "I2"
                ),
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

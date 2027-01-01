"""White-box testing, mutation testing.

Function: traffic_app.routes.find_routes
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 11, killed: 11, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 11 / 11 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import road, sample
from traffic_app.routes import _walk, find_routes


MUTANTS = {
    "M1": Mutant(
        "ROR",
        find_routes,
        "if start not in road_map:",
        "if start in road_map:",
    ),
    "M2": Mutant(
        "SVR",
        find_routes,
        "if start not in road_map:",
        "if end not in road_map:",
    ),
    "M3": Mutant(
        "ROR", find_routes, "if end not in road_map:", "if end in road_map:"
    ),
    "M4": Mutant(
        "SVR",
        find_routes,
        "if end not in road_map:",
        "if start not in road_map:",
    ),
    "M5": Mutant("ROR", find_routes, "if start == end:", "if start != end:"),
    "M6": Mutant("SVR", find_routes, "if start == end:", "if end == end:"),
    "M7": Mutant("SVR", find_routes, "if start == end:", "if start == start:"),
    "M8": Mutant(
        "SVR",
        find_routes,
        "_walk(open_map, end, [start], [], routes)",
        "_walk(open_map, start, [start], [], routes)",
    ),
    "M9": Mutant(
        "ROR",
        find_routes,
        "link for link in links if route_penalty(data, link[1]) is not None",
        "link for link in links if route_penalty(data, link[1]) is None",
    ),
    "M10": Mutant("ROR", _walk, "if current == end:", "if current != end:"),
    "M11": Mutant(
        "ROR",
        _walk,
        "if neighbour not in visited:",
        "if neighbour in visited:",
    ),
}


class FindRoutesMutationTest(unittest.TestCase):

    def test_found(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Kills: M1 (ROR), M3 (ROR), M5 (ROR), M6 (SVR), M7 (SVR), M8 (SVR), M9
        #   (ROR), M10 (ROR), M11 (ROR)
        data = sample(roads=[road("R1")], incidents=[])
        # Expected: [["R1"]]
        # Actual: [["R1"]]
        result = find_routes(data, "I1", "I2")
        self.assertEqual(result, [["R1"]])
        mutants = {
            name: MUTANTS[name]
            for name in [
                "M1",
                "M3",
                "M5",
                "M6",
                "M7",
                "M8",
                "M9",
                "M10",
                "M11",
            ]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: find_routes(
                    sample(roads=[road("R1")], incidents=[]), "I1", "I2"
                ),
            ),
            [],
        )

    def test_no_end(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Kills: M2 (SVR), M4 (SVR)
        data = sample()
        # Expected: ValueError containing "Unknown intersection: Y"
        # Actual: ValueError: Unknown intersection: Y.
        with self.assertRaisesRegex(ValueError, "Unknown intersection: Y"):
            find_routes(data, "I2", "Y")
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M2", "M4"]}
        self.assertEqual(
            survivors(mutants, lambda: find_routes(sample(), "I2", "Y")), []
        )

    def test_no_start(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Kills: M1 (ROR), M2 (SVR)
        data = sample()
        # Expected: ValueError containing "Unknown intersection: X"
        # Actual: ValueError: Unknown intersection: X.
        with self.assertRaisesRegex(ValueError, "Unknown intersection: X"):
            find_routes(data, "X", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M1", "M2"]}
        self.assertEqual(
            survivors(mutants, lambda: find_routes(sample(), "X", "I2")), []
        )

    def test_same(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Kills: M1 (ROR), M3 (ROR), M5 (ROR)
        data = sample()
        # Expected: ValueError containing "are the same"
        # Actual: ValueError: Start and end are the same.
        with self.assertRaisesRegex(ValueError, "are the same"):
            find_routes(data, "I2", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M1", "M3", "M5"]}
        self.assertEqual(
            survivors(mutants, lambda: find_routes(sample(), "I2", "I2")), []
        )


if __name__ == "__main__":
    unittest.main()

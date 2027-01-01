"""White-box testing, mutation testing.

Function: traffic_app.routes.build_road_map
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 5, killed: 5, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 5 / 5 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import road, sample
from traffic_app.routes import build_road_map


MUTANTS = {
    "M1": Mutant(
        "COR",
        build_road_map,
        "if start not in road_map or end not in road_map:",
        "if start not in road_map and end not in road_map:",
    ),
    "M2": Mutant(
        "ROR",
        build_road_map,
        "if start not in road_map or end not in road_map:",
        "if start in road_map or end not in road_map:",
    ),
    "M3": Mutant(
        "SVR",
        build_road_map,
        "if start not in road_map or end not in road_map:",
        "if end not in road_map or end not in road_map:",
    ),
    "M4": Mutant(
        "ROR",
        build_road_map,
        "if start not in road_map or end not in road_map:",
        "if start not in road_map or end in road_map:",
    ),
    "M5": Mutant(
        "SVR",
        build_road_map,
        "if start not in road_map or end not in road_map:",
        "if start not in road_map or start not in road_map:",
    ),
}


class BuildRoadMapMutationTest(unittest.TestCase):

    def test_skipped(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Kills: M1 (COR), M2 (ROR), M3 (SVR)
        data = sample(
            intersections=[{"id": "I2", "name": "B"}], roads=[road("R1")]
        )
        # Expected: {"I2": []}
        # Actual: {"I2": []}
        result = build_road_map(data)
        self.assertEqual(result, {"I2": []})
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M3"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: build_road_map(
                    sample(
                        intersections=[{"id": "I2", "name": "B"}],
                        roads=[road("R1")],
                    )
                ),
            ),
            [],
        )

    def test_unknown_end(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Kills: M4 (ROR), M5 (SVR)
        data = sample(
            intersections=[{"id": "I1", "name": "A"}], roads=[road("R1")]
        )
        # Expected: {"I1": []}
        # Actual: {"I1": []}
        result = build_road_map(data)
        self.assertEqual(result, {"I1": []})
        mutants = {name: MUTANTS[name] for name in ["M4", "M5"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: build_road_map(
                    sample(
                        intersections=[{"id": "I1", "name": "A"}],
                        roads=[road("R1")],
                    )
                ),
            ),
            [],
        )

    def test_connected(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Kills: M2 (ROR), M4 (ROR)
        data = sample(
            intersections=[
                {"id": "I1", "name": "A"},
                {"id": "I2", "name": "B"},
            ],
            roads=[road("R1", "I2", "I1")],
        )
        # Expected: {"I1": [("I2", "R1")], "I2": [("I1", "R1")]}
        # Actual: {"I1": [("I2", "R1")], "I2": [("I1", "R1")]}
        result = build_road_map(data)
        self.assertEqual(result, {"I1": [("I2", "R1")], "I2": [("I1", "R1")]})
        mutants = {name: MUTANTS[name] for name in ["M2", "M4"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: build_road_map(
                    sample(
                        intersections=[
                            {"id": "I1", "name": "A"},
                            {"id": "I2", "name": "B"},
                        ],
                        roads=[road("R1", "I2", "I1")],
                    )
                ),
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

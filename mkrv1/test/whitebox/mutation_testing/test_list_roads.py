"""White-box testing, mutation testing.

Function: traffic_app.roads.list_roads
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 1, killed: 1, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 1 / 1 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import road, sample
from traffic_app.roads import list_roads


MUTANTS = {
    "M1": Mutant(
        "UOI",
        list_roads,
        'return sorted(data.get("roads", []), key=lambda road: road["id"])',
        'return sorted(data.get("roads", []), key=lambda road: not road["id"])',
    ),
}


class ListRoadsMutationTest(unittest.TestCase):

    def test_only_path(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.list_roads
        # Kills: M1 (UOI)
        data = sample(roads=[road("R2"), road("R1")])
        # Expected: IDs ["R1", "R2"]
        # Actual: IDs ["R1", "R2"]
        result = list_roads(data)
        self.assertEqual([item["id"] for item in result], ["R1", "R2"])
        mutants = {name: MUTANTS[name] for name in ["M1"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: list_roads(sample(roads=[road("R2"), road("R1")])),
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

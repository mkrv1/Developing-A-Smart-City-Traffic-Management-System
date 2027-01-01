"""White-box testing, mutation testing.

Function: traffic_app.roads.find_road
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 2, killed: 2, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 2 / 2 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import road, sample
from traffic_app.roads import find_road


MUTANTS = {
    "M1": Mutant(
        "UOI", find_road, "if not _is_text(road_id):", "if _is_text(road_id):"
    ),
    "M2": Mutant(
        "ROR",
        find_road,
        'if road["id"] == road_id:',
        'if road["id"] != road_id:',
    ),
}


class FindRoadMutationTest(unittest.TestCase):

    def test_first_matches(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Kills: M1 (UOI), M2 (ROR)
        data = sample(roads=[road("R1")])
        # Expected: result["id"] is "R1"
        # Actual: result["id"] is "R1"
        result = find_road(data, "R1")
        self.assertEqual(result["id"], "R1")
        mutants = {name: MUTANTS[name] for name in ["M1", "M2"]}
        self.assertEqual(
            survivors(
                mutants, lambda: find_road(sample(roads=[road("R1")]), "R1")
            ),
            [],
        )

    def test_invalid_id(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Kills: M1 (UOI)
        data = sample()
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Road ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            find_road(data, "  ")
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M1"]}
        self.assertEqual(
            survivors(mutants, lambda: find_road(sample(), "  ")), []
        )

    def test_no_roads(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Kills: M1 (UOI)
        data = sample(roads=[])
        # Expected: None
        # Actual: None
        result = find_road(data, "R1")
        self.assertIsNone(result)
        mutants = {name: MUTANTS[name] for name in ["M1"]}
        self.assertEqual(
            survivors(mutants, lambda: find_road(sample(roads=[]), "R1")), []
        )


if __name__ == "__main__":
    unittest.main()

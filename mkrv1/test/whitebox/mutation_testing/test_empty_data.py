"""White-box testing, mutation testing.

Function: traffic_app.storage.empty_data
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 1, killed: 1, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 1 / 1 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from traffic_app.storage import empty_data


MUTANTS = {
    "M1": Mutant(
        "UOI",
        empty_data,
        "return {key: [] for key in LIST_KEYS}",
        "return {key: not [] for key in LIST_KEYS}",
    ),
}


class EmptyDataMutationTest(unittest.TestCase):

    def test_only_path(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.storage.empty_data
        # Kills: M1 (UOI)
        # Expected: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = empty_data()
        self.assertEqual(
            result,
            {"intersections": [], "roads": [], "traffic": [], "incidents": []},
        )
        mutants = {name: MUTANTS[name] for name in ["M1"]}
        self.assertEqual(survivors(mutants, lambda: empty_data()), [])


if __name__ == "__main__":
    unittest.main()

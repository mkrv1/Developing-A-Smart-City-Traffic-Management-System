"""White-box testing, mutation testing.

Function: traffic_app.traffic.find_roads_without_traffic
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 1, killed: 1, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 1 / 1 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import road, sample
from traffic_app.traffic import find_roads_without_traffic


MUTANTS = {
    "M1": Mutant(
        "ROR",
        find_roads_without_traffic,
        'if get_road_traffic(data, road["id"]) is None:',
        'if get_road_traffic(data, road["id"]) is not None:',
    ),
}


class FindRoadsWithoutTrafficMutationTest(unittest.TestCase):

    def test_without_record(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Kills: M1 (ROR)
        data = sample(roads=[road("R1")], traffic=[])
        # Expected: ["R1"]
        # Actual: ["R1"]
        result = find_roads_without_traffic(data)
        self.assertEqual(result, ["R1"])
        mutants = {name: MUTANTS[name] for name in ["M1"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: find_roads_without_traffic(
                    sample(roads=[road("R1")], traffic=[])
                ),
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

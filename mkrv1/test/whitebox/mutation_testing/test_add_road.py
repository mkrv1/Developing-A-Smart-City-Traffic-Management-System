"""White-box testing, mutation testing.

Function: traffic_app.roads.add_road
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 3, killed: 3, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 3 / 3 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import sample
from traffic_app.roads import add_road


MUTANTS = {
    "M1": Mutant("SVR", add_road, '"name": name,', '"name": road_id,'),
    "M2": Mutant("SVR", add_road, '"start": start,', '"start": end,'),
    "M3": Mutant(
        "SVR", add_road, '"distance": distance,', '"distance": name,'
    ),
}


class AddRoadMutationTest(unittest.TestCase):

    def test_road_added(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Kills: M1 (SVR), M2 (SVR), M3 (SVR)
        data = sample()
        # Expected: result is {"id": "R8", "name": "Canal Street", "start":
        #   "I2", "end": "I5", "distance": 4.0}
        # Actual: result is {"id": "R8", "name": "Canal Street", "start": "I2",
        #   "end": "I5", "distance": 4.0}
        result = add_road(data, "R8", "Canal Street", "I2", "I5", 4.0)
        self.assertEqual(
            result,
            {
                "id": "R8",
                "name": "Canal Street",
                "start": "I2",
                "end": "I5",
                "distance": 4.0,
            },
        )
        self.assertEqual(data["roads"][-1], result)
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M3"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: add_road(
                    sample(), "R8", "Canal Street", "I2", "I5", 4.0
                ),
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

"""White-box testing, concolic testing.

Function: traffic_app.roads.add_road
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] validate_road(road) raises
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import sample, trace_path
from traffic_app.roads import add_road


SYMBOLS = {"distance": "Real"}
DOMAIN = ["distance >= -200", "distance <= 200"]
CONDITIONS = {
    1: "Or(distance <= 0, distance > 100)",
}
PATHS = {
    "invalid_road": [1],
    "road_added": [-1],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)
SEED = {"distance": 1.0}


def run(distance):
    """Build the inputs from the symbols and call the function."""
    data = sample()
    return add_road(data, "R8", "Canal Street", "I2", "I5", distance)


class AddRoadConcolicTest(unittest.TestCase):

    def test_iteration_1_road_added(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1]
        # Expected: {"id": "R8", "name": "Canal Street", "start": "I2", "end":
        #   "I5", "distance": 1.0}
        # Actual: {"id": "R8", "name": "Canal Street", "start": "I2", "end":
        #   "I5", "distance": 1.0}
        result = run(distance=1.0)
        self.assertEqual(
            result,
            {
                "id": "R8",
                "name": "Canal Street",
                "start": "I2",
                "end": "I5",
                "distance": 1.0,
            },
        )

    def test_iteration_2_invalid_road(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
        # Expected: ValueError containing "Distance must be greater than 0"
        # Actual: ValueError: Distance must be greater than 0 and at most 100
        #   km.
        with self.assertRaisesRegex(
            ValueError, "Distance must be greater than 0"
        ):
            run(distance=101.0)

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Expected: starting from SEED, negating and solving finds all 2 paths,
        #   and each one executes different lines
        # Actual: 2 paths, 2 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(add_road, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 2)


if __name__ == "__main__":
    unittest.main()

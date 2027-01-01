"""White-box testing, symbolic execution.

Function: traffic_app.roads.add_road
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] validate_road(road) raises

Symbolic execution tree:
    [1]?
      yes:
        => path invalid_road
      no:
        => path road_added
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


def run(distance):
    """Build the inputs from the symbols and call the function."""
    data = sample()
    return add_road(data, "R8", "Canal Street", "I2", "I5", distance)


class AddRoadSymbolicExecutionTest(unittest.TestCase):

    def test_invalid_road(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Path condition: [1]
        # z3 solution: distance = 101.0
        # Expected: ValueError containing "Distance must be greater than 0"
        # Actual: ValueError: Distance must be greater than 0 and at most 100
        #   km.
        with self.assertRaisesRegex(
            ValueError, "Distance must be greater than 0"
        ):
            run(distance=101.0)

    def test_road_added(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Path condition: NOT [1]
        # z3 solution: distance = 1.0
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

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Expected: z3 solves all 2 path conditions, the solved inputs take 2
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 2 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(add_road, lambda: run(**values)))
        self.assertEqual(len(traces), 2)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

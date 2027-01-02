"""White-box testing, symbolic execution.

Function: traffic_app.roads.delete_road
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] the road does not exist
    [2] the road has a traffic record
    [3] the road has an active incident

Symbolic execution tree:
    [1]?
      yes:
        => path no_road
      no:
        [2]?
          yes:
            => path traffic
          no:
            [3]?
              yes:
                => path incident
              no:
                => path deleted
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import incident, record, sample, trace_path
from traffic_app.roads import delete_road


SYMBOLS = {
    "road_id": "String",
    "has_traffic": "Bool",
    "has_active_incident": "Bool",
}
DOMAIN = ["is_id(road_id)"]
CONDITIONS = {
    1: "Not(known_road(road_id))",
    2: "has_traffic",
    3: "has_active_incident",
}
PATHS = {
    "no_road": [1],
    "traffic": [-1, 2],
    "incident": [-1, -2, 3],
    "deleted": [-1, -2, -3],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(road_id, has_traffic, has_active_incident):
    """Build the inputs from the symbols and call the function."""
    data = sample(
        traffic=[record(road_id)] if has_traffic else [],
        incidents=[incident("N1", road_id, active=has_active_incident)],
    )
    return delete_road(data, road_id)


class DeleteRoadSymbolicExecutionTest(unittest.TestCase):

    def test_no_road(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Path condition: [1]
        # z3 solution: road_id = "R", has_traffic = False, has_active_incident
        #   = False
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(road_id="R", has_traffic=False, has_active_incident=False)

    def test_traffic(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Path condition: NOT [1] AND [2]
        # z3 solution: road_id = "R1", has_traffic = True, has_active_incident
        #   = False
        # Expected: ValueError containing "in use by traffic"
        # Actual: ValueError: Road R1 is in use by traffic records.
        with self.assertRaisesRegex(ValueError, "in use by traffic"):
            run(road_id="R1", has_traffic=True, has_active_incident=False)

    def test_incident(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # z3 solution: road_id = "R1", has_traffic = False, has_active_incident
        #   = True
        # Expected: ValueError containing "active incident"
        # Actual: ValueError: Road R1 has an active incident.
        with self.assertRaisesRegex(ValueError, "active incident"):
            run(road_id="R1", has_traffic=False, has_active_incident=True)

    def test_deleted(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Path condition: NOT [1] AND NOT [2] AND NOT [3]
        # z3 solution: road_id = "R1", has_traffic = False, has_active_incident
        #   = False
        # Expected: result["id"] is "R1"
        # Actual: result["id"] is "R1"
        result = run(
            road_id="R1", has_traffic=False, has_active_incident=False
        )
        self.assertEqual(result["id"], "R1")

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Expected: z3 solves all 4 path conditions, the solved inputs take 4
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 4 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(delete_road, lambda: run(**values)))
        self.assertEqual(len(traces), 4)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

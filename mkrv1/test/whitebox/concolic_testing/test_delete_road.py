"""White-box testing, concolic testing.

Function: traffic_app.roads.delete_road
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] the road does not exist
    [2] the road has a traffic record
    [3] the road has an active incident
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
SEED = {"road_id": "R1", "has_traffic": False, "has_active_incident": False}


def run(road_id, has_traffic, has_active_incident):
    """Build the inputs from the symbols and call the function."""
    data = sample(
        traffic=[record(road_id)] if has_traffic else [],
        incidents=[incident("N1", road_id, active=has_active_incident)],
    )
    return delete_road(data, road_id)


class DeleteRoadConcolicTest(unittest.TestCase):

    def test_iteration_1_deleted(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1] AND NOT [2] AND NOT [3]
        # Expected: result["id"] is "R1"
        # Actual: result["id"] is "R1"
        result = run(
            road_id="R1", has_traffic=False, has_active_incident=False
        )
        self.assertEqual(result["id"], "R1")

    def test_iteration_2_incident(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # From iteration 1: keep NOT [1] AND NOT [2], negate [3] and solve
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # Expected: ValueError containing "active incident"
        # Actual: ValueError: Road R1 has an active incident.
        with self.assertRaisesRegex(ValueError, "active incident"):
            run(road_id="R1", has_traffic=False, has_active_incident=True)

    def test_iteration_3_traffic(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # From iteration 1: keep NOT [1], negate [2] and solve
        # Path condition: NOT [1] AND [2]
        # Expected: ValueError containing "in use by traffic"
        # Actual: ValueError: Road R1 is in use by traffic records.
        with self.assertRaisesRegex(ValueError, "in use by traffic"):
            run(road_id="R1", has_traffic=True, has_active_incident=False)

    def test_iteration_4_no_road(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(road_id="R", has_traffic=False, has_active_incident=False)

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Expected: starting from SEED, negating and solving finds all 4 paths,
        #   and each one executes different lines
        # Actual: 4 paths, 4 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(delete_road, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 4)


if __name__ == "__main__":
    unittest.main()

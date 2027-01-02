"""White-box testing, concolic testing.

Function: traffic_app.traffic.apply_incident_effects
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] the road does not exist
    [2] the road has no record
    [3] there is an incident
    [4] the incident is active and on this road
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import incident, record, sample, trace_path
from traffic_app.traffic import apply_incident_effects


SYMBOLS = {
    "road_id": "String",
    "has_record": "Bool",
    "incidents": "Int",
    "is_active": "Bool",
    "same_road": "Bool",
}
DOMAIN = ["is_id(road_id)", "incidents >= 0", "incidents <= 1"]
CONDITIONS = {
    1: "Not(known_road(road_id))",
    2: "Not(has_record)",
    3: "incidents == 1",
    4: "And(is_active, same_road)",
}
PATHS = {
    "no_road": [1],
    "no_data": [-1, 2, -3],
    "no_incident": [-1, -2, -3],
    "not_counted": [-1, -2, 3, -4],
    "counted": [-1, -2, 3, 4],
    "no_data_not_counted": [-1, 2, 3, -4],
    "no_data_counted": [-1, 2, 3, 4],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)
SEED = {
    "road_id": "R1",
    "has_record": False,
    "incidents": 1,
    "is_active": True,
    "same_road": True,
}


def run(road_id, has_record, incidents, is_active, same_road):
    """Build the inputs from the symbols and call the function."""
    stored = incident(
        "N1", road_id if same_road else "other", active=is_active
    )
    data = sample(
        traffic=[record(road_id, "medium")] if has_record else [],
        incidents=[stored][:incidents],
    )
    return apply_incident_effects(data, road_id)


class ApplyIncidentEffectsConcolicTest(unittest.TestCase):

    def test_iteration_1_no_data_counted(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1] AND [2] AND [3] AND [4]
        # Expected: {"road_id": "R1", "base": 0, "extra": 1, "score": 1}
        # Actual: {"road_id": "R1", "base": 0, "extra": 1, "score": 1}
        result = run(
            road_id="R1",
            has_record=False,
            incidents=1,
            is_active=True,
            same_road=True,
        )
        self.assertEqual(
            result, {"road_id": "R1", "base": 0, "extra": 1, "score": 1}
        )

    def test_iteration_2_no_data_not_counted(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # From iteration 1: keep NOT [1] AND [2] AND [3], negate [4] and solve
        # Path condition: NOT [1] AND [2] AND [3] AND NOT [4]
        # Expected: {"road_id": "R1", "base": 0, "extra": 0, "score": 0}
        # Actual: {"road_id": "R1", "base": 0, "extra": 0, "score": 0}
        result = run(
            road_id="R1",
            has_record=False,
            incidents=1,
            is_active=False,
            same_road=True,
        )
        self.assertEqual(
            result, {"road_id": "R1", "base": 0, "extra": 0, "score": 0}
        )

    def test_iteration_3_no_data(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # From iteration 1: keep NOT [1] AND [2], negate [3] and solve
        # Path condition: NOT [1] AND [2] AND NOT [3]
        # Expected: {"road_id": "R1", "base": 0, "extra": 0, "score": 0}
        # Actual: {"road_id": "R1", "base": 0, "extra": 0, "score": 0}
        result = run(
            road_id="R1",
            has_record=False,
            incidents=0,
            is_active=False,
            same_road=False,
        )
        self.assertEqual(
            result, {"road_id": "R1", "base": 0, "extra": 0, "score": 0}
        )

    def test_iteration_4_no_incident(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # From iteration 1: keep NOT [1], negate [2] and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3]
        # Expected: {"road_id": "R1", "base": 2, "extra": 0, "score": 2}
        # Actual: {"road_id": "R1", "base": 2, "extra": 0, "score": 2}
        result = run(
            road_id="R1",
            has_record=True,
            incidents=0,
            is_active=False,
            same_road=False,
        )
        self.assertEqual(
            result, {"road_id": "R1", "base": 2, "extra": 0, "score": 2}
        )

    def test_iteration_5_no_road(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(
                road_id="R",
                has_record=False,
                incidents=0,
                is_active=False,
                same_road=False,
            )

    def test_iteration_6_not_counted(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # From iteration 4: keep NOT [1] AND NOT [2], negate [3] and solve
        # Path condition: NOT [1] AND NOT [2] AND [3] AND NOT [4]
        # Expected: {"road_id": "R1", "base": 2, "extra": 0, "score": 2}
        # Actual: {"road_id": "R1", "base": 2, "extra": 0, "score": 2}
        result = run(
            road_id="R1",
            has_record=True,
            incidents=1,
            is_active=False,
            same_road=False,
        )
        self.assertEqual(
            result, {"road_id": "R1", "base": 2, "extra": 0, "score": 2}
        )

    def test_iteration_7_counted(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # From iteration 6: keep NOT [1] AND NOT [2] AND [3], negate [4] and
        #   solve
        # Path condition: NOT [1] AND NOT [2] AND [3] AND [4]
        # Expected: {"road_id": "R1", "base": 2, "extra": 1, "score": 3}
        # Actual: {"road_id": "R1", "base": 2, "extra": 1, "score": 3}
        result = run(
            road_id="R1",
            has_record=True,
            incidents=1,
            is_active=True,
            same_road=True,
        )
        self.assertEqual(
            result, {"road_id": "R1", "base": 2, "extra": 1, "score": 3}
        )

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Expected: starting from SEED, negating and solving finds all 7 paths,
        #   and each one executes different lines
        # Actual: 7 paths, 7 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(apply_incident_effects, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 7)


if __name__ == "__main__":
    unittest.main()

"""White-box testing, symbolic execution.

Function: traffic_app.traffic.apply_incident_effects
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] the road does not exist
    [2] the road has no record
    [3] there is an incident
    [4] the incident is active and on this road

Symbolic execution tree:
    [1]?
      yes:
        => path no_road
      no:
        [2]?
          yes:
            [3]?
              yes:
                [4]?
                  yes:
                    => path no_data_counted
                  no:
                    => path no_data_not_counted
              no:
                => path no_data
          no:
            [3]?
              yes:
                [4]?
                  yes:
                    => path counted
                  no:
                    => path not_counted
              no:
                => path no_incident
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


class ApplyIncidentEffectsSymbolicExecutionTest(unittest.TestCase):

    def test_no_road(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Path condition: [1]
        # z3 solution: road_id = "R", has_record = False, incidents = 0,
        #   is_active = False, same_road = False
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

    def test_no_data(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Path condition: NOT [1] AND [2] AND NOT [3]
        # z3 solution: road_id = "R1", has_record = False, incidents = 0,
        #   is_active = False, same_road = False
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

    def test_no_incident(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Path condition: NOT [1] AND NOT [2] AND NOT [3]
        # z3 solution: road_id = "R1", has_record = True, incidents = 0,
        #   is_active = False, same_road = False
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

    def test_not_counted(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Path condition: NOT [1] AND NOT [2] AND [3] AND NOT [4]
        # z3 solution: road_id = "R1", has_record = True, incidents = 1,
        #   is_active = False, same_road = True
        # Expected: {"road_id": "R1", "base": 2, "extra": 0, "score": 2}
        # Actual: {"road_id": "R1", "base": 2, "extra": 0, "score": 2}
        result = run(
            road_id="R1",
            has_record=True,
            incidents=1,
            is_active=False,
            same_road=True,
        )
        self.assertEqual(
            result, {"road_id": "R1", "base": 2, "extra": 0, "score": 2}
        )

    def test_counted(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Path condition: NOT [1] AND NOT [2] AND [3] AND [4]
        # z3 solution: road_id = "R1", has_record = True, incidents = 1,
        #   is_active = True, same_road = True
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

    def test_no_data_not_counted(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Path condition: NOT [1] AND [2] AND [3] AND NOT [4]
        # z3 solution: road_id = "R1", has_record = False, incidents = 1,
        #   is_active = False, same_road = True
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

    def test_no_data_counted(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Path condition: NOT [1] AND [2] AND [3] AND [4]
        # z3 solution: road_id = "R1", has_record = False, incidents = 1,
        #   is_active = True, same_road = True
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

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Expected: z3 solves all 7 path conditions, the solved inputs take 7
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 7 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(
                trace_path(apply_incident_effects, lambda: run(**values))
            )
        self.assertEqual(len(traces), 7)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

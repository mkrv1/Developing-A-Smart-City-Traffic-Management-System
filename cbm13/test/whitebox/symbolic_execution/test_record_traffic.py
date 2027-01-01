"""White-box testing, symbolic execution.

Function: traffic_app.traffic.record_traffic
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] the road does not exist
    [2] validate_level raises
    [3] updated_at is not ISO text
    [4] updated_at has a time zone

Symbolic execution tree:
    [1]?
      yes:
        => path no_road
      no:
        [2]?
          yes:
            => path bad_level
          no:
            [3]?
              yes:
                => path bad_time
              no:
                [4]?
                  yes:
                    => path zone
                  no:
                    => path recorded
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import sample, trace_path
from traffic_app.traffic import record_traffic


SYMBOLS = {
    "road_id": "String",
    "level": "String",
    "is_iso": "Bool",
    "has_zone": "Bool",
}
DOMAIN = ["is_id(road_id)", "is_word(level)"]
CONDITIONS = {
    1: "Not(known_road(road_id))",
    2: 'Not(one_of(level, "low", "medium", "high"))',
    3: "Not(is_iso)",
    4: "has_zone",
}
PATHS = {
    "no_road": [1],
    "bad_level": [-1, 2],
    "bad_time": [-1, -2, 3],
    "zone": [-1, -2, -3, 4],
    "recorded": [-1, -2, -3, -4],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(road_id, level, is_iso, has_zone):
    """Build the inputs from the symbols and call the function."""
    data = sample()
    time = "2026-12-31T11:00:00" if is_iso else "soon"
    if has_zone:
        time += "+00:00"
    return record_traffic(data, road_id, level, time)


class RecordTrafficSymbolicExecutionTest(unittest.TestCase):

    def test_no_road(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Path condition: [1]
        # z3 solution: road_id = "R", level = "a", is_iso = False, has_zone =
        #   False
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(road_id="R", level="a", is_iso=False, has_zone=False)

    def test_bad_level(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Path condition: NOT [1] AND [2]
        # z3 solution: road_id = "R1", level = "m", is_iso = False, has_zone =
        #   False
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Traffic level must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            run(road_id="R1", level="m", is_iso=False, has_zone=False)

    def test_bad_time(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # z3 solution: road_id = "R1", level = "high", is_iso = False, has_zone
        #   = False
        # Expected: ValueError containing "Time must be ISO"
        # Actual: ValueError: Time must be ISO text such as
        #   2026-12-31T09:00:00.
        with self.assertRaisesRegex(ValueError, "Time must be ISO"):
            run(road_id="R1", level="high", is_iso=False, has_zone=False)

    def test_zone(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4]
        # z3 solution: road_id = "R1", level = "high", is_iso = True, has_zone
        #   = True
        # Expected: ValueError containing "time zone"
        # Actual: ValueError: Time must not include a time zone.
        with self.assertRaisesRegex(ValueError, "time zone"):
            run(road_id="R1", level="high", is_iso=True, has_zone=True)

    def test_recorded(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4]
        # z3 solution: road_id = "R1", level = "high", is_iso = True, has_zone
        #   = False
        # Expected: {"road_id": "R1", "level": "high", "updated_at":
        #   "2026-12-31T11:00:00"}
        # Actual: {"road_id": "R1", "level": "high", "updated_at":
        #   "2026-12-31T11:00:00"}
        result = run(road_id="R1", level="high", is_iso=True, has_zone=False)
        self.assertEqual(
            result,
            {
                "road_id": "R1",
                "level": "high",
                "updated_at": "2026-12-31T11:00:00",
            },
        )

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Expected: z3 solves all 5 path conditions, the solved inputs take 5
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 5 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(record_traffic, lambda: run(**values)))
        self.assertEqual(len(traces), 5)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

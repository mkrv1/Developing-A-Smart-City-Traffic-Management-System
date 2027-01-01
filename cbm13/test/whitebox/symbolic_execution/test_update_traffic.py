"""White-box testing, symbolic execution.

Function: traffic_app.traffic.update_traffic
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] the road does not exist
    [2] the road has no record
    [3] validate_level raises
    [4] updated_at is not valid ISO text
    [5] updated_at is older than the latest record

Symbolic execution tree:
    [1]?
      yes:
        => path no_road
      no:
        [2]?
          yes:
            => path no_record
          no:
            [3]?
              yes:
                => path bad_level
              no:
                [4]?
                  yes:
                    => path bad_time
                  no:
                    [5]?
                      yes:
                        => path older
                      no:
                        => path updated
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import record, sample, trace_path
from traffic_app.traffic import update_traffic


SYMBOLS = {
    "road_id": "String",
    "has_record": "Bool",
    "level": "String",
    "is_iso": "Bool",
    "minute": "Int",
}
DOMAIN = ["is_id(road_id)", "is_word(level)", "minute >= 0", "minute <= 59"]
CONDITIONS = {
    1: "Not(known_road(road_id))",
    2: "Not(has_record)",
    3: 'Not(one_of(level, "low", "medium", "high"))',
    4: "Not(is_iso)",
    5: "minute < 30",
}
PATHS = {
    "no_road": [1],
    "no_record": [-1, 2],
    "bad_level": [-1, -2, 3],
    "bad_time": [-1, -2, -3, 4],
    "older": [-1, -2, -3, -4, 5],
    "updated": [-1, -2, -3, -4, -5],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(road_id, has_record, level, is_iso, minute):
    """Build the inputs from the symbols and call the function."""
    data = sample(
        traffic=[record(road_id, "low", "09:30")] if has_record else []
    )
    time = f"2026-12-31T09:{minute:02d}:00" if is_iso else "later"
    return update_traffic(data, road_id, level, time)


class UpdateTrafficSymbolicExecutionTest(unittest.TestCase):

    def test_no_road(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Path condition: [1]
        # z3 solution: road_id = "R", has_record = False, level = "a", is_iso =
        #   False, minute = 0
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(
                road_id="R",
                has_record=False,
                level="a",
                is_iso=False,
                minute=0,
            )

    def test_no_record(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Path condition: NOT [1] AND [2]
        # z3 solution: road_id = "R1", has_record = False, level = "a", is_iso
        #   = False, minute = 0
        # Expected: ValueError containing "Use record_traffic first"
        # Actual: ValueError: Road R1 has no traffic record. Use record_traffic
        #   first.
        with self.assertRaisesRegex(ValueError, "Use record_traffic first"):
            run(
                road_id="R1",
                has_record=False,
                level="a",
                is_iso=False,
                minute=0,
            )

    def test_bad_level(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # z3 solution: road_id = "R1", has_record = True, level = "m", is_iso =
        #   False, minute = 0
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Traffic level must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            run(
                road_id="R1",
                has_record=True,
                level="m",
                is_iso=False,
                minute=0,
            )

    def test_bad_time(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4]
        # z3 solution: road_id = "R1", has_record = True, level = "medium",
        #   is_iso = False, minute = 0
        # Expected: ValueError containing "Time must be ISO"
        # Actual: ValueError: Time must be ISO text such as
        #   2026-12-31T09:00:00.
        with self.assertRaisesRegex(ValueError, "Time must be ISO"):
            run(
                road_id="R1",
                has_record=True,
                level="medium",
                is_iso=False,
                minute=0,
            )

    def test_older(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND [5]
        # z3 solution: road_id = "R1", has_record = True, level = "high",
        #   is_iso = True, minute = 0
        # Expected: ValueError containing "older than the latest"
        # Actual: ValueError: The new time is older than the latest record.
        with self.assertRaisesRegex(ValueError, "older than the latest"):
            run(
                road_id="R1",
                has_record=True,
                level="high",
                is_iso=True,
                minute=0,
            )

    def test_updated(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [5]
        # z3 solution: road_id = "R1", has_record = True, level = "low", is_iso
        #   = True, minute = 30
        # Expected: {"road_id": "R1", "level": "low", "updated_at":
        #   "2026-12-31T09:30:00"}
        # Actual: {"road_id": "R1", "level": "low", "updated_at":
        #   "2026-12-31T09:30:00"}
        result = run(
            road_id="R1", has_record=True, level="low", is_iso=True, minute=30
        )
        self.assertEqual(
            result,
            {
                "road_id": "R1",
                "level": "low",
                "updated_at": "2026-12-31T09:30:00",
            },
        )

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Expected: z3 solves all 6 path conditions, the solved inputs take 6
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 6 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(update_traffic, lambda: run(**values)))
        self.assertEqual(len(traces), 6)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

"""White-box testing, symbolic execution.

Function: traffic_app.traffic.flag_outdated_traffic
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] now is not valid ISO text
    [2] max_age_minutes is not a number
    [3] max_age_minutes is not greater than 0
    [4] there is a road
    [5] the road has no record
    [6] the latest record is older than max_age_minutes

Symbolic execution tree:
    [1]?
      yes:
        => path bad_now
      no:
        [2]?
          yes:
            => path age_type
          no:
            [3]?
              yes:
                => path age_range
              no:
                [4]?
                  yes:
                    [5]?
                      yes:
                        => path no_data
                      no:
                        [6]?
                          yes:
                            => path outdated
                          no:
                            => path recent
                  no:
                    => path no_roads
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import record, road, sample, trace_path
from traffic_app.traffic import flag_outdated_traffic


SYMBOLS = {
    "is_iso": "Bool",
    "is_number": "Bool",
    "maximum_age": "Real",
    "roads": "Int",
    "has_record": "Bool",
    "age": "Int",
}
DOMAIN = [
    "maximum_age >= -90",
    "maximum_age <= 90",
    "roads >= 0",
    "roads <= 1",
    "age >= 1",
    "age <= 50",
]
CONDITIONS = {
    1: "Not(is_iso)",
    2: "Not(is_number)",
    3: "maximum_age <= 0",
    4: "roads == 1",
    5: "Not(has_record)",
    6: "age > maximum_age",
}
PATHS = {
    "bad_now": [1],
    "age_type": [-1, 2],
    "age_range": [-1, -2, 3],
    "no_roads": [-1, -2, -3, -4],
    "no_data": [-1, -2, -3, 4, 5],
    "outdated": [-1, -2, -3, 4, -5, 6],
    "recent": [-1, -2, -3, 4, -5, -6],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(is_iso, is_number, maximum_age, roads, has_record, age):
    """Build the inputs from the symbols and call the function."""
    data = sample(
        roads=[road("R1")][:roads],
        traffic=[record("R1", time=f"11:{60 - age}")] if has_record else [],
    )
    now = "2026-12-31T12:00:00" if is_iso else "noon"
    return flag_outdated_traffic(
        data, now, maximum_age if is_number else "old"
    )


class FlagOutdatedTrafficSymbolicExecutionTest(unittest.TestCase):

    def test_bad_now(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Path condition: [1]
        # z3 solution: is_iso = False, is_number = False, maximum_age = 0.0,
        #   roads = 0, has_record = False, age = 1
        # Expected: ValueError containing "Time must be ISO"
        # Actual: ValueError: Time must be ISO text such as
        #   2026-12-31T09:00:00.
        with self.assertRaisesRegex(ValueError, "Time must be ISO"):
            run(
                is_iso=False,
                is_number=False,
                maximum_age=0.0,
                roads=0,
                has_record=False,
                age=1,
            )

    def test_age_type(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Path condition: NOT [1] AND [2]
        # z3 solution: is_iso = True, is_number = False, maximum_age = 0.0,
        #   roads = 0, has_record = False, age = 1
        # Expected: ValueError containing "must be a number"
        # Actual: ValueError: Maximum age must be a number.
        with self.assertRaisesRegex(ValueError, "must be a number"):
            run(
                is_iso=True,
                is_number=False,
                maximum_age=0.0,
                roads=0,
                has_record=False,
                age=1,
            )

    def test_age_range(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # z3 solution: is_iso = True, is_number = True, maximum_age = 0.0,
        #   roads = 0, has_record = False, age = 1
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Maximum age must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            run(
                is_iso=True,
                is_number=True,
                maximum_age=0.0,
                roads=0,
                has_record=False,
                age=1,
            )

    def test_no_roads(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4]
        # z3 solution: is_iso = True, is_number = True, maximum_age = 0.5,
        #   roads = 0, has_record = False, age = 1
        # Expected: []
        # Actual: []
        result = run(
            is_iso=True,
            is_number=True,
            maximum_age=0.5,
            roads=0,
            has_record=False,
            age=1,
        )
        self.assertEqual(result, [])

    def test_no_data(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND [5]
        # z3 solution: is_iso = True, is_number = True, maximum_age = 0.5,
        #   roads = 1, has_record = False, age = 1
        # Expected: []
        # Actual: []
        result = run(
            is_iso=True,
            is_number=True,
            maximum_age=0.5,
            roads=1,
            has_record=False,
            age=1,
        )
        self.assertEqual(result, [])

    def test_outdated(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5]
        #   AND [6]
        # z3 solution: is_iso = True, is_number = True, maximum_age = 0.5,
        #   roads = 1, has_record = True, age = 1
        # Expected: ["R1"]
        # Actual: ["R1"]
        result = run(
            is_iso=True,
            is_number=True,
            maximum_age=0.5,
            roads=1,
            has_record=True,
            age=1,
        )
        self.assertEqual(result, ["R1"])

    def test_recent(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5]
        #   AND NOT [6]
        # z3 solution: is_iso = True, is_number = True, maximum_age = 1.0,
        #   roads = 1, has_record = True, age = 1
        # Expected: []
        # Actual: []
        result = run(
            is_iso=True,
            is_number=True,
            maximum_age=1.0,
            roads=1,
            has_record=True,
            age=1,
        )
        self.assertEqual(result, [])

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Expected: z3 solves all 7 path conditions, the solved inputs take 7
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 7 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(
                trace_path(flag_outdated_traffic, lambda: run(**values))
            )
        self.assertEqual(len(traces), 7)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

"""White-box testing, concolic testing.

Function: traffic_app.traffic.flag_outdated_traffic
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] now is not valid ISO text
    [2] max_age_minutes is not a number
    [3] max_age_minutes is not greater than 0
    [4] there is a road
    [5] the road has no record
    [6] the latest record is older than max_age_minutes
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
SEED = {
    "is_iso": True,
    "is_number": True,
    "maximum_age": 1.0,
    "roads": 1,
    "has_record": True,
    "age": 1,
}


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


class FlagOutdatedTrafficConcolicTest(unittest.TestCase):

    def test_iteration_1_recent(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5]
        #   AND NOT [6]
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

    def test_iteration_2_outdated(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # From iteration 1: keep NOT [1] AND NOT [2] AND NOT [3] AND [4] AND
        #   NOT [5], negate [6] and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5]
        #   AND [6]
        # Expected: ["R1"]
        # Actual: ["R1"]
        result = run(
            is_iso=True,
            is_number=True,
            maximum_age=0.25,
            roads=1,
            has_record=True,
            age=1,
        )
        self.assertEqual(result, ["R1"])

    def test_iteration_3_no_data(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # From iteration 1: keep NOT [1] AND NOT [2] AND NOT [3] AND [4],
        #   negate [5] and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND [5]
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

    def test_iteration_4_no_roads(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # From iteration 1: keep NOT [1] AND NOT [2] AND NOT [3], negate [4]
        #   and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4]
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

    def test_iteration_5_age_range(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # From iteration 1: keep NOT [1] AND NOT [2], negate [3] and solve
        # Path condition: NOT [1] AND NOT [2] AND [3]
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

    def test_iteration_6_age_type(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # From iteration 1: keep NOT [1], negate [2] and solve
        # Path condition: NOT [1] AND [2]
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

    def test_iteration_7_bad_now(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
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

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Expected: starting from SEED, negating and solving finds all 7 paths,
        #   and each one executes different lines
        # Actual: 7 paths, 7 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(flag_outdated_traffic, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 7)


if __name__ == "__main__":
    unittest.main()

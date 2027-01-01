"""White-box testing, concolic testing.

Function: traffic_app.traffic.get_road_traffic
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] the road does not exist
    [2] there is a record 1
    [3] record 1 is for another road
    [4] there is a record 2
    [5] record 2 is for another road
    [6] record 2 is the road's first record or at least as new as record 1
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import record, sample, trace_path
from traffic_app.traffic import get_road_traffic


SYMBOLS = {
    "road_id": "String",
    "records": "Int",
    "first_is_other": "Bool",
    "second_is_other": "Bool",
    "minute_1": "Int",
    "minute_2": "Int",
}
DOMAIN = [
    "is_id(road_id)",
    "records >= 0",
    "records <= 2",
    "minute_1 >= 0",
    "minute_1 <= 59",
    "minute_2 >= 0",
    "minute_2 <= 59",
]
CONDITIONS = {
    1: "Not(known_road(road_id))",
    2: "records >= 1",
    3: "first_is_other",
    4: "records >= 2",
    5: "second_is_other",
    6: "Or(first_is_other, minute_2 >= minute_1)",
}
PATHS = {
    "no_road": [1],
    "no_records": [-1, -2],
    "other_road": [-1, 2, 3, -4],
    "one_record": [-1, 2, -3, -4],
    "second_other_road": [-1, 2, -3, 4, 5],
    "second_newer": [-1, 2, -3, 4, -5, 6],
    "second_older": [-1, 2, -3, 4, -5, -6],
    "both_other_roads": [-1, 2, 3, 4, 5],
    "second_is_first_match": [-1, 2, 3, 4, -5, 6],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)
SEED = {
    "road_id": "R1",
    "records": 2,
    "first_is_other": True,
    "second_is_other": False,
    "minute_1": 0,
    "minute_2": 0,
}


def run(road_id, records, first_is_other, second_is_other, minute_1, minute_2):
    """Build the inputs from the symbols and call the function."""
    first = record(
        "other" if first_is_other else road_id, "high", f"09:{minute_1:02d}"
    )
    second = record(
        "other" if second_is_other else road_id, "low", f"09:{minute_2:02d}"
    )
    data = sample(traffic=[first, second][:records])
    return get_road_traffic(data, road_id)


class GetRoadTrafficConcolicTest(unittest.TestCase):

    def test_iteration_1_second_is_first_match(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1] AND [2] AND [3] AND [4] AND NOT [5] AND [6]
        # Expected: result["level"] is "low"
        # Actual: result["level"] is "low"
        result = run(
            road_id="R1",
            records=2,
            first_is_other=True,
            second_is_other=False,
            minute_1=0,
            minute_2=0,
        )
        self.assertEqual(result["level"], "low")

    def test_iteration_2_both_other_roads(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # From iteration 1: keep NOT [1] AND [2] AND [3] AND [4], negate [5]
        #   and solve
        # Path condition: NOT [1] AND [2] AND [3] AND [4] AND [5]
        # Expected: None
        # Actual: None
        result = run(
            road_id="R1",
            records=2,
            first_is_other=True,
            second_is_other=True,
            minute_1=0,
            minute_2=0,
        )
        self.assertIsNone(result)

    def test_iteration_3_other_road(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # From iteration 1: keep NOT [1] AND [2] AND [3], negate [4] and solve
        # Path condition: NOT [1] AND [2] AND [3] AND NOT [4]
        # Expected: None
        # Actual: None
        result = run(
            road_id="R1",
            records=1,
            first_is_other=True,
            second_is_other=False,
            minute_1=0,
            minute_2=0,
        )
        self.assertIsNone(result)

    def test_iteration_4_one_record(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # From iteration 1: keep NOT [1] AND [2], negate [3] and solve
        # Path condition: NOT [1] AND [2] AND NOT [3] AND NOT [4]
        # Expected: result["level"] is "high"
        # Actual: result["level"] is "high"
        result = run(
            road_id="R1",
            records=1,
            first_is_other=False,
            second_is_other=False,
            minute_1=0,
            minute_2=0,
        )
        self.assertEqual(result["level"], "high")

    def test_iteration_5_no_records(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # From iteration 1: keep NOT [1], negate [2] and solve
        # Path condition: NOT [1] AND NOT [2]
        # Expected: None
        # Actual: None
        result = run(
            road_id="R1",
            records=0,
            first_is_other=False,
            second_is_other=False,
            minute_1=0,
            minute_2=0,
        )
        self.assertIsNone(result)

    def test_iteration_6_no_road(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(
                road_id="R",
                records=0,
                first_is_other=False,
                second_is_other=False,
                minute_1=0,
                minute_2=0,
            )

    def test_iteration_7_second_newer(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # From iteration 4: keep NOT [1] AND [2] AND NOT [3], negate [4] and
        #   solve
        # Path condition: NOT [1] AND [2] AND NOT [3] AND [4] AND NOT [5] AND
        #   [6]
        # Expected: result["level"] is "low"
        # Actual: result["level"] is "low"
        result = run(
            road_id="R1",
            records=2,
            first_is_other=False,
            second_is_other=False,
            minute_1=0,
            minute_2=0,
        )
        self.assertEqual(result["level"], "low")

    def test_iteration_8_second_older(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # From iteration 7: keep NOT [1] AND [2] AND NOT [3] AND [4] AND NOT
        #   [5], negate [6] and solve
        # Path condition: NOT [1] AND [2] AND NOT [3] AND [4] AND NOT [5] AND
        #   NOT [6]
        # Expected: result["level"] is "high"
        # Actual: result["level"] is "high"
        result = run(
            road_id="R1",
            records=2,
            first_is_other=False,
            second_is_other=False,
            minute_1=1,
            minute_2=0,
        )
        self.assertEqual(result["level"], "high")

    def test_iteration_9_second_other_road(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # From iteration 7: keep NOT [1] AND [2] AND NOT [3] AND [4], negate
        #   [5] and solve
        # Path condition: NOT [1] AND [2] AND NOT [3] AND [4] AND [5]
        # Expected: result["level"] is "high"
        # Actual: result["level"] is "high"
        result = run(
            road_id="R1",
            records=2,
            first_is_other=False,
            second_is_other=True,
            minute_1=0,
            minute_2=0,
        )
        self.assertEqual(result["level"], "high")

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Expected: starting from SEED, negating and solving finds all 9 paths,
        #   and each one executes different lines
        # Actual: 9 paths, 9 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(get_road_traffic, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 9)


if __name__ == "__main__":
    unittest.main()

"""White-box testing, symbolic execution.

Function: traffic_app.traffic.get_road_traffic
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] the road does not exist
    [2] there is a record 1
    [3] record 1 is for another road
    [4] there is a record 2
    [5] record 2 is for another road
    [6] record 2 is the road's first record or at least as new as record 1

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
                    [5]?
                      yes:
                        => path both_other_roads
                      no:
                        [6]?
                          yes:
                            => path second_is_first_match
                          no: => infeasible
                  no:
                    => path other_road
              no:
                [4]?
                  yes:
                    [5]?
                      yes:
                        => path second_other_road
                      no:
                        [6]?
                          yes:
                            => path second_newer
                          no:
                            => path second_older
                  no:
                    => path one_record
          no:
            => path no_records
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


class GetRoadTrafficSymbolicExecutionTest(unittest.TestCase):

    def test_no_road(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Path condition: [1]
        # z3 solution: road_id = "R", records = 0, first_is_other = False,
        #   second_is_other = False, minute_1 = 0, minute_2 = 0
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

    def test_no_records(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Path condition: NOT [1] AND NOT [2]
        # z3 solution: road_id = "R1", records = 0, first_is_other = False,
        #   second_is_other = False, minute_1 = 0, minute_2 = 0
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

    def test_other_road(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Path condition: NOT [1] AND [2] AND [3] AND NOT [4]
        # z3 solution: road_id = "R1", records = 1, first_is_other = True,
        #   second_is_other = False, minute_1 = 0, minute_2 = 0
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

    def test_one_record(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Path condition: NOT [1] AND [2] AND NOT [3] AND NOT [4]
        # z3 solution: road_id = "R1", records = 1, first_is_other = False,
        #   second_is_other = False, minute_1 = 0, minute_2 = 0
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

    def test_second_other_road(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Path condition: NOT [1] AND [2] AND NOT [3] AND [4] AND [5]
        # z3 solution: road_id = "R1", records = 2, first_is_other = False,
        #   second_is_other = True, minute_1 = 0, minute_2 = 0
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

    def test_second_newer(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Path condition: NOT [1] AND [2] AND NOT [3] AND [4] AND NOT [5] AND
        #   [6]
        # z3 solution: road_id = "R1", records = 2, first_is_other = False,
        #   second_is_other = False, minute_1 = 0, minute_2 = 0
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

    def test_second_older(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Path condition: NOT [1] AND [2] AND NOT [3] AND [4] AND NOT [5] AND
        #   NOT [6]
        # z3 solution: road_id = "R1", records = 2, first_is_other = False,
        #   second_is_other = False, minute_1 = 1, minute_2 = 0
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

    def test_both_other_roads(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Path condition: NOT [1] AND [2] AND [3] AND [4] AND [5]
        # z3 solution: road_id = "R1", records = 2, first_is_other = True,
        #   second_is_other = True, minute_1 = 0, minute_2 = 0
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

    def test_second_is_first_match(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Path condition: NOT [1] AND [2] AND [3] AND [4] AND NOT [5] AND [6]
        # z3 solution: road_id = "R1", records = 2, first_is_other = True,
        #   second_is_other = False, minute_1 = 0, minute_2 = 0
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

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Expected: z3 solves all 9 path conditions, the solved inputs take 9
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 9 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(get_road_traffic, lambda: run(**values)))
        self.assertEqual(len(traces), 9)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

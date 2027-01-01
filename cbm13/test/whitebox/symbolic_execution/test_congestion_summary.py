"""White-box testing, symbolic execution.

Function: traffic_app.traffic.congestion_summary
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] there is a road 1
    [2] road 1 has no record
    [3] there are roads 2 and 3 (with no records)
    [4] there are no roads
    [5] at least half of all roads are high
    [6] any road is high

Symbolic execution tree:
    [1]?
      yes:
        [2]?
          yes:
            [3]?
              yes:
                [4]?
                  yes: => infeasible
                  no:
                    [5]?
                      yes: => infeasible
                      no:
                        [6]?
                          yes: => infeasible
                          no:
                            => path three_no_data
              no:
                [4]?
                  yes: => infeasible
                  no:
                    [5]?
                      yes: => infeasible
                      no:
                        [6]?
                          yes: => infeasible
                          no:
                            => path no_data
          no:
            [3]?
              yes:
                [4]?
                  yes: => infeasible
                  no:
                    [5]?
                      yes: => infeasible
                      no:
                        [6]?
                          yes:
                            => path one_high_of_three
                          no:
                            => path one_low_of_three
              no:
                [4]?
                  yes: => infeasible
                  no:
                    [5]?
                      yes:
                        => path one_high
                      no:
                        [6]?
                          yes: => infeasible
                          no:
                            => path one_low
      no:
        [4]?
          yes:
            => path no_roads
          no: => infeasible
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import record, road, sample, trace_path
from traffic_app.traffic import congestion_summary


SYMBOLS = {"roads": "Int", "has_record": "Bool", "is_high": "Bool"}
DOMAIN = ["Or(roads == 0, roads == 1, roads == 3)"]
CONDITIONS = {
    1: "roads >= 1",
    2: "Not(has_record)",
    3: "roads == 3",
    4: "roads == 0",
    5: "And(has_record, is_high, 2 >= roads)",
    6: "And(has_record, is_high)",
}
PATHS = {
    "no_roads": [-1, 4],
    "no_data": [1, 2, -3, -4, -5, -6],
    "one_high": [1, -2, -3, -4, 5],
    "one_low": [1, -2, -3, -4, -5, -6],
    "one_high_of_three": [1, -2, 3, -4, -5, 6],
    "three_no_data": [1, 2, 3, -4, -5, -6],
    "one_low_of_three": [1, -2, 3, -4, -5, -6],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(roads, has_record, is_high):
    """Build the inputs from the symbols and call the function."""
    data = sample(
        roads=[road("R1"), road("R2"), road("R3")][:roads],
        traffic=(
            [record("R1", "high" if is_high else "low")] if has_record else []
        ),
    )
    return congestion_summary(data)


class CongestionSummarySymbolicExecutionTest(unittest.TestCase):

    def test_no_roads(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Path condition: NOT [1] AND [4]
        # z3 solution: roads = 0, has_record = False, is_high = False
        # Expected: result["status"] is "no roads"
        # Actual: result["status"] is "no roads"
        result = run(roads=0, has_record=False, is_high=False)
        self.assertEqual(result["status"], "no roads")

    def test_no_data(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Path condition: [1] AND [2] AND NOT [3] AND NOT [4] AND NOT [5] AND
        #   NOT [6]
        # z3 solution: roads = 1, has_record = False, is_high = False
        # Expected: result["no_data"] is 1
        # Actual: result["no_data"] is 1
        result = run(roads=1, has_record=False, is_high=False)
        self.assertEqual(result["no_data"], 1)
        self.assertEqual(result["status"], "light")

    def test_one_high(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Path condition: [1] AND NOT [2] AND NOT [3] AND NOT [4] AND [5]
        # z3 solution: roads = 1, has_record = True, is_high = True
        # Expected: result["status"] is "heavy"
        # Actual: result["status"] is "heavy"
        result = run(roads=1, has_record=True, is_high=True)
        self.assertEqual(result["status"], "heavy")

    def test_one_low(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Path condition: [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT [5]
        #   AND NOT [6]
        # z3 solution: roads = 1, has_record = True, is_high = False
        # Expected: result["low"] is 1
        # Actual: result["low"] is 1
        result = run(roads=1, has_record=True, is_high=False)
        self.assertEqual(result["low"], 1)
        self.assertEqual(result["status"], "light")

    def test_one_high_of_three(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Path condition: [1] AND NOT [2] AND [3] AND NOT [4] AND NOT [5] AND
        #   [6]
        # z3 solution: roads = 3, has_record = True, is_high = True
        # Expected: result["status"] is "moderate"
        # Actual: result["status"] is "moderate"
        result = run(roads=3, has_record=True, is_high=True)
        self.assertEqual(result["status"], "moderate")

    def test_three_no_data(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Path condition: [1] AND [2] AND [3] AND NOT [4] AND NOT [5] AND NOT
        #   [6]
        # z3 solution: roads = 3, has_record = False, is_high = False
        # Expected: result["no_data"] is 3
        # Actual: result["no_data"] is 3
        result = run(roads=3, has_record=False, is_high=False)
        self.assertEqual(result["no_data"], 3)
        self.assertEqual(result["status"], "light")

    def test_one_low_of_three(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Path condition: [1] AND NOT [2] AND [3] AND NOT [4] AND NOT [5] AND
        #   NOT [6]
        # z3 solution: roads = 3, has_record = True, is_high = False
        # Expected: result["low"] is 1
        # Actual: result["low"] is 1
        result = run(roads=3, has_record=True, is_high=False)
        self.assertEqual(result["low"], 1)
        self.assertEqual(result["status"], "light")

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Expected: z3 solves all 7 path conditions, the solved inputs take 7
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 7 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(congestion_summary, lambda: run(**values)))
        self.assertEqual(len(traces), 7)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

"""White-box testing, concolic testing.

Function: traffic_app.traffic.congestion_summary
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] there is a road 1
    [2] road 1 has no record
    [3] there are roads 2 and 3 (with no records)
    [4] there are no roads
    [5] at least half of all roads are high
    [6] any road is high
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
SEED = {"roads": 3, "has_record": True, "is_high": False}


def run(roads, has_record, is_high):
    """Build the inputs from the symbols and call the function."""
    data = sample(
        roads=[road("R1"), road("R2"), road("R3")][:roads],
        traffic=(
            [record("R1", "high" if is_high else "low")] if has_record else []
        ),
    )
    return congestion_summary(data)


class CongestionSummaryConcolicTest(unittest.TestCase):

    def test_iteration_1_one_low_of_three(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Seed input: the concrete input that starts the search
        # Path condition: [1] AND NOT [2] AND [3] AND NOT [4] AND NOT [5] AND
        #   NOT [6]
        # Expected: result["low"] is 1
        # Actual: result["low"] is 1
        result = run(roads=3, has_record=True, is_high=False)
        self.assertEqual(result["low"], 1)
        self.assertEqual(result["status"], "light")

    def test_iteration_2_one_high_of_three(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # From iteration 1: keep [1] AND NOT [2] AND [3] AND NOT [4] AND NOT
        #   [5], negate [6] and solve
        # Path condition: [1] AND NOT [2] AND [3] AND NOT [4] AND NOT [5] AND
        #   [6]
        # Expected: result["status"] is "moderate"
        # Actual: result["status"] is "moderate"
        result = run(roads=3, has_record=True, is_high=True)
        self.assertEqual(result["status"], "moderate")

    def test_iteration_3_one_low(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # From iteration 1: keep [1] AND NOT [2], negate [3] and solve
        # Path condition: [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT [5]
        #   AND NOT [6]
        # Expected: result["low"] is 1
        # Actual: result["low"] is 1
        result = run(roads=1, has_record=True, is_high=False)
        self.assertEqual(result["low"], 1)
        self.assertEqual(result["status"], "light")

    def test_iteration_4_no_data(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # From iteration 1: keep [1], negate [2] and solve
        # Path condition: [1] AND [2] AND NOT [3] AND NOT [4] AND NOT [5] AND
        #   NOT [6]
        # Expected: result["no_data"] is 1
        # Actual: result["no_data"] is 1
        result = run(roads=1, has_record=False, is_high=False)
        self.assertEqual(result["no_data"], 1)
        self.assertEqual(result["status"], "light")

    def test_iteration_5_no_roads(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # From iteration 1: negate [1] and solve
        # Path condition: NOT [1] AND [4]
        # Expected: result["status"] is "no roads"
        # Actual: result["status"] is "no roads"
        result = run(roads=0, has_record=False, is_high=False)
        self.assertEqual(result["status"], "no roads")

    def test_iteration_6_one_high(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # From iteration 3: keep [1] AND NOT [2] AND NOT [3] AND NOT [4],
        #   negate [5] and solve
        # Path condition: [1] AND NOT [2] AND NOT [3] AND NOT [4] AND [5]
        # Expected: result["status"] is "heavy"
        # Actual: result["status"] is "heavy"
        result = run(roads=1, has_record=True, is_high=True)
        self.assertEqual(result["status"], "heavy")

    def test_iteration_7_three_no_data(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # From iteration 4: keep [1] AND [2], negate [3] and solve
        # Path condition: [1] AND [2] AND [3] AND NOT [4] AND NOT [5] AND NOT
        #   [6]
        # Expected: result["no_data"] is 3
        # Actual: result["no_data"] is 3
        result = run(roads=3, has_record=False, is_high=False)
        self.assertEqual(result["no_data"], 3)
        self.assertEqual(result["status"], "light")

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Expected: starting from SEED, negating and solving finds all 7 paths,
        #   and each one executes different lines
        # Actual: 7 paths, 7 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(congestion_summary, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 7)


if __name__ == "__main__":
    unittest.main()

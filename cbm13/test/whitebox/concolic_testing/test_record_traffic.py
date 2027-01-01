"""White-box testing, concolic testing.

Function: traffic_app.traffic.record_traffic
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] the road does not exist
    [2] validate_level raises
    [3] updated_at is not ISO text
    [4] updated_at has a time zone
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
SEED = {"road_id": "R1", "level": "high", "is_iso": True, "has_zone": False}


def run(road_id, level, is_iso, has_zone):
    """Build the inputs from the symbols and call the function."""
    data = sample()
    time = "2026-12-31T11:00:00" if is_iso else "soon"
    if has_zone:
        time += "+00:00"
    return record_traffic(data, road_id, level, time)


class RecordTrafficConcolicTest(unittest.TestCase):

    def test_iteration_1_recorded(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4]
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

    def test_iteration_2_zone(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # From iteration 1: keep NOT [1] AND NOT [2] AND NOT [3], negate [4]
        #   and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4]
        # Expected: ValueError containing "time zone"
        # Actual: ValueError: Time must not include a time zone.
        with self.assertRaisesRegex(ValueError, "time zone"):
            run(road_id="R1", level="high", is_iso=True, has_zone=True)

    def test_iteration_3_bad_time(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # From iteration 1: keep NOT [1] AND NOT [2], negate [3] and solve
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # Expected: ValueError containing "Time must be ISO"
        # Actual: ValueError: Time must be ISO text such as
        #   2026-12-31T09:00:00.
        with self.assertRaisesRegex(ValueError, "Time must be ISO"):
            run(road_id="R1", level="medium", is_iso=False, has_zone=False)

    def test_iteration_4_bad_level(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # From iteration 1: keep NOT [1], negate [2] and solve
        # Path condition: NOT [1] AND [2]
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Traffic level must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            run(road_id="R1", level="m", is_iso=False, has_zone=False)

    def test_iteration_5_no_road(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(road_id="R", level="a", is_iso=False, has_zone=False)

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Expected: starting from SEED, negating and solving finds all 5 paths,
        #   and each one executes different lines
        # Actual: 5 paths, 5 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(record_traffic, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 5)


if __name__ == "__main__":
    unittest.main()

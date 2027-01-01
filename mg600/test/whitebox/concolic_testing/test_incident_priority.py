"""White-box testing, concolic testing.

Function: traffic_app.incidents.incident_priority
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] the incident does not exist
    [2] the incident is resolved
    [3] the road's latest traffic is high
    [4] another active incident is on the road
    [5] score == 1
    [6] score == 2
    [7] score == 3
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import LEVELS, incident, record, sample, trace_path
from traffic_app.incidents import incident_priority


SYMBOLS = {
    "exists": "Bool",
    "is_active": "Bool",
    "weight": "Int",
    "high_traffic": "Bool",
    "has_other": "Bool",
}
DOMAIN = ["weight >= 1", "weight <= 3"]
CONDITIONS = {
    1: "Not(exists)",
    2: "Not(is_active)",
    3: "high_traffic",
    4: "has_other",
    5: "weight + If(high_traffic, 1, 0) + If(has_other, 1, 0) == 1",
    6: "weight + If(high_traffic, 1, 0) + If(has_other, 1, 0) == 2",
    7: "weight + If(high_traffic, 1, 0) + If(has_other, 1, 0) == 3",
}
PATHS = {
    "missing": [1],
    "resolved": [-1, 2],
    "low": [-1, -2, -3, -4, 5],
    "medium": [-1, -2, -3, -4, -5, 6],
    "high": [-1, -2, -3, -4, -5, -6, 7],
    "low_other": [-1, -2, -3, 4, -5, 6],
    "medium_other": [-1, -2, -3, 4, -5, -6, 7],
    "high_other": [-1, -2, -3, 4, -5, -6, -7],
    "low_traffic": [-1, -2, 3, -4, -5, 6],
    "medium_traffic": [-1, -2, 3, -4, -5, -6, 7],
    "high_traffic": [-1, -2, 3, -4, -5, -6, -7],
    "low_both": [-1, -2, 3, 4, -5, -6, 7],
    "medium_both": [-1, -2, 3, 4, -5, -6, -7],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)
SEED = {
    "exists": True,
    "is_active": True,
    "weight": 2,
    "high_traffic": True,
    "has_other": True,
}


def run(exists, is_active, weight, high_traffic, has_other):
    """Build the inputs from the symbols and call the function."""
    stored = (
        [incident("N1", severity=LEVELS[weight - 1], active=is_active)]
        if exists
        else []
    )
    if has_other:
        stored.append(incident("N2"))
    data = sample(
        traffic=[record("R1", "high")] if high_traffic else [],
        incidents=stored,
    )
    return incident_priority(data, "N1")


class IncidentPriorityConcolicTest(unittest.TestCase):

    def test_iteration_1_medium_both(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1] AND NOT [2] AND [3] AND [4] AND NOT [5] AND
        #   NOT [6] AND NOT [7]
        # Expected: "critical"
        # Actual: "critical"
        result = run(
            exists=True,
            is_active=True,
            weight=2,
            high_traffic=True,
            has_other=True,
        )
        self.assertEqual(result, "critical")

    def test_iteration_2_low_both(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # From iteration 1: keep NOT [1] AND NOT [2] AND [3] AND [4] AND NOT
        #   [5] AND NOT [6], negate [7] and solve
        # Path condition: NOT [1] AND NOT [2] AND [3] AND [4] AND NOT [5] AND
        #   NOT [6] AND [7]
        # Expected: "high"
        # Actual: "high"
        result = run(
            exists=True,
            is_active=True,
            weight=1,
            high_traffic=True,
            has_other=True,
        )
        self.assertEqual(result, "high")

    def test_iteration_3_low_traffic(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # From iteration 1: keep NOT [1] AND NOT [2] AND [3], negate [4] and
        #   solve
        # Path condition: NOT [1] AND NOT [2] AND [3] AND NOT [4] AND NOT [5]
        #   AND [6]
        # Expected: "medium"
        # Actual: "medium"
        result = run(
            exists=True,
            is_active=True,
            weight=1,
            high_traffic=True,
            has_other=False,
        )
        self.assertEqual(result, "medium")

    def test_iteration_4_low(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # From iteration 1: keep NOT [1] AND NOT [2], negate [3] and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND [5]
        # Expected: "low"
        # Actual: "low"
        result = run(
            exists=True,
            is_active=True,
            weight=1,
            high_traffic=False,
            has_other=False,
        )
        self.assertEqual(result, "low")

    def test_iteration_5_resolved(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # From iteration 1: keep NOT [1], negate [2] and solve
        # Path condition: NOT [1] AND [2]
        # Expected: "none"
        # Actual: "none"
        result = run(
            exists=True,
            is_active=False,
            weight=1,
            high_traffic=False,
            has_other=False,
        )
        self.assertEqual(result, "none")

    def test_iteration_6_missing(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Incident N1 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(
                exists=False,
                is_active=False,
                weight=1,
                high_traffic=False,
                has_other=False,
            )

    def test_iteration_7_medium_traffic(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # From iteration 3: keep NOT [1] AND NOT [2] AND [3] AND NOT [4] AND
        #   NOT [5], negate [6] and solve
        # Path condition: NOT [1] AND NOT [2] AND [3] AND NOT [4] AND NOT [5]
        #   AND NOT [6] AND [7]
        # Expected: "high"
        # Actual: "high"
        result = run(
            exists=True,
            is_active=True,
            weight=2,
            high_traffic=True,
            has_other=False,
        )
        self.assertEqual(result, "high")

    def test_iteration_8_medium(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # From iteration 4: keep NOT [1] AND NOT [2] AND NOT [3] AND NOT [4],
        #   negate [5] and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [5] AND [6]
        # Expected: "medium"
        # Actual: "medium"
        result = run(
            exists=True,
            is_active=True,
            weight=2,
            high_traffic=False,
            has_other=False,
        )
        self.assertEqual(result, "medium")

    def test_iteration_9_low_other(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # From iteration 4: keep NOT [1] AND NOT [2] AND NOT [3], negate [4]
        #   and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5]
        #   AND [6]
        # Expected: "medium"
        # Actual: "medium"
        result = run(
            exists=True,
            is_active=True,
            weight=1,
            high_traffic=False,
            has_other=True,
        )
        self.assertEqual(result, "medium")

    def test_iteration_10_high_traffic(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # From iteration 7: keep NOT [1] AND NOT [2] AND [3] AND NOT [4] AND
        #   NOT [5] AND NOT [6], negate [7] and solve
        # Path condition: NOT [1] AND NOT [2] AND [3] AND NOT [4] AND NOT [5]
        #   AND NOT [6] AND NOT [7]
        # Expected: "critical"
        # Actual: "critical"
        result = run(
            exists=True,
            is_active=True,
            weight=3,
            high_traffic=True,
            has_other=False,
        )
        self.assertEqual(result, "critical")

    def test_iteration_11_high(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # From iteration 8: keep NOT [1] AND NOT [2] AND NOT [3] AND NOT [4]
        #   AND NOT [5], negate [6] and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [5] AND NOT [6] AND [7]
        # Expected: "high"
        # Actual: "high"
        result = run(
            exists=True,
            is_active=True,
            weight=3,
            high_traffic=False,
            has_other=False,
        )
        self.assertEqual(result, "high")

    def test_iteration_12_medium_other(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # From iteration 9: keep NOT [1] AND NOT [2] AND NOT [3] AND [4] AND
        #   NOT [5], negate [6] and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5]
        #   AND NOT [6] AND [7]
        # Expected: "high"
        # Actual: "high"
        result = run(
            exists=True,
            is_active=True,
            weight=2,
            high_traffic=False,
            has_other=True,
        )
        self.assertEqual(result, "high")

    def test_iteration_13_high_other(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # From iteration 12: keep NOT [1] AND NOT [2] AND NOT [3] AND [4] AND
        #   NOT [5] AND NOT [6], negate [7] and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5]
        #   AND NOT [6] AND NOT [7]
        # Expected: "critical"
        # Actual: "critical"
        result = run(
            exists=True,
            is_active=True,
            weight=3,
            high_traffic=False,
            has_other=True,
        )
        self.assertEqual(result, "critical")

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Expected: starting from SEED, negating and solving finds all 13
        #   paths, and each one executes different lines
        # Actual: 13 paths, 13 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(incident_priority, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 13)


if __name__ == "__main__":
    unittest.main()

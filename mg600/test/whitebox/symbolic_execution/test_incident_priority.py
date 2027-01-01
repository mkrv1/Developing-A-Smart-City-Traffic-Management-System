"""White-box testing, symbolic execution.

Function: traffic_app.incidents.incident_priority
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] the incident does not exist
    [2] the incident is resolved
    [3] the road's latest traffic is high
    [4] another active incident is on the road
    [5] score == 1
    [6] score == 2
    [7] score == 3

Symbolic execution tree:
    [1]?
      yes:
        => path missing
      no:
        [2]?
          yes:
            => path resolved
          no:
            [3]?
              yes:
                [4]?
                  yes:
                    [5]?
                      yes: => infeasible
                      no:
                        [6]?
                          yes: => infeasible
                          no:
                            [7]?
                              yes:
                                => path low_both
                              no:
                                => path medium_both
                  no:
                    [5]?
                      yes: => infeasible
                      no:
                        [6]?
                          yes:
                            => path low_traffic
                          no:
                            [7]?
                              yes:
                                => path medium_traffic
                              no:
                                => path high_traffic
              no:
                [4]?
                  yes:
                    [5]?
                      yes: => infeasible
                      no:
                        [6]?
                          yes:
                            => path low_other
                          no:
                            [7]?
                              yes:
                                => path medium_other
                              no:
                                => path high_other
                  no:
                    [5]?
                      yes:
                        => path low
                      no:
                        [6]?
                          yes:
                            => path medium
                          no:
                            [7]?
                              yes:
                                => path high
                              no: => infeasible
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


class IncidentPrioritySymbolicExecutionTest(unittest.TestCase):

    def test_missing(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Path condition: [1]
        # z3 solution: exists = False, is_active = False, weight = 1,
        #   high_traffic = False, has_other = False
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

    def test_resolved(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Path condition: NOT [1] AND [2]
        # z3 solution: exists = True, is_active = False, weight = 1,
        #   high_traffic = False, has_other = False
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

    def test_low(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND [5]
        # z3 solution: exists = True, is_active = True, weight = 1,
        #   high_traffic = False, has_other = False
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

    def test_medium(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [5] AND [6]
        # z3 solution: exists = True, is_active = True, weight = 2,
        #   high_traffic = False, has_other = False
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

    def test_high(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [5] AND NOT [6] AND [7]
        # z3 solution: exists = True, is_active = True, weight = 3,
        #   high_traffic = False, has_other = False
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

    def test_low_other(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5]
        #   AND [6]
        # z3 solution: exists = True, is_active = True, weight = 1,
        #   high_traffic = False, has_other = True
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

    def test_medium_other(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5]
        #   AND NOT [6] AND [7]
        # z3 solution: exists = True, is_active = True, weight = 2,
        #   high_traffic = False, has_other = True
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

    def test_high_other(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5]
        #   AND NOT [6] AND NOT [7]
        # z3 solution: exists = True, is_active = True, weight = 3,
        #   high_traffic = False, has_other = True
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

    def test_low_traffic(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Path condition: NOT [1] AND NOT [2] AND [3] AND NOT [4] AND NOT [5]
        #   AND [6]
        # z3 solution: exists = True, is_active = True, weight = 1,
        #   high_traffic = True, has_other = False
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

    def test_medium_traffic(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Path condition: NOT [1] AND NOT [2] AND [3] AND NOT [4] AND NOT [5]
        #   AND NOT [6] AND [7]
        # z3 solution: exists = True, is_active = True, weight = 2,
        #   high_traffic = True, has_other = False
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

    def test_high_traffic(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Path condition: NOT [1] AND NOT [2] AND [3] AND NOT [4] AND NOT [5]
        #   AND NOT [6] AND NOT [7]
        # z3 solution: exists = True, is_active = True, weight = 3,
        #   high_traffic = True, has_other = False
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

    def test_low_both(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Path condition: NOT [1] AND NOT [2] AND [3] AND [4] AND NOT [5] AND
        #   NOT [6] AND [7]
        # z3 solution: exists = True, is_active = True, weight = 1,
        #   high_traffic = True, has_other = True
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

    def test_medium_both(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Path condition: NOT [1] AND NOT [2] AND [3] AND [4] AND NOT [5] AND
        #   NOT [6] AND NOT [7]
        # z3 solution: exists = True, is_active = True, weight = 2,
        #   high_traffic = True, has_other = True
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

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Expected: z3 solves all 13 path conditions, the solved inputs take 13
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 13 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(incident_priority, lambda: run(**values)))
        self.assertEqual(len(traces), 13)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

"""White-box testing, mutation testing.

Function: traffic_app.incidents.incident_priority
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 12, killed: 12, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 12 / 12 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import incident, record, sample
from traffic_app.incidents import incident_priority


MUTANTS = {
    "M1": Mutant(
        "UOI",
        incident_priority,
        'if not incident["active"]:',
        'if incident["active"]:',
    ),
    "M2": Mutant(
        "COR",
        incident_priority,
        'if latest is not None and latest["level"] == "high":',
        'if latest is not None or latest["level"] == "high":',
    ),
    "M3": Mutant("AOR", incident_priority, "score += 1", "score -= 1"),
    "M4": Mutant(
        "ROR",
        incident_priority,
        "if len(same_road) > 1:",
        "if len(same_road) >= 1:",
    ),
    "M5": Mutant(
        "ROR",
        incident_priority,
        "if len(same_road) > 1:",
        "if len(same_road) < 1:",
    ),
    "M6": Mutant("AOR", incident_priority, "score += 1", "score -= 1", 2),
    "M7": Mutant("ROR", incident_priority, "if score == 1:", "if score != 1:"),
    "M8": Mutant("ROR", incident_priority, "if score == 2:", "if score != 2:"),
    "M9": Mutant("ROR", incident_priority, "if score == 3:", "if score != 3:"),
    "M10": Mutant(
        "ROR",
        incident_priority,
        'if latest is not None and latest["level"] == "high":',
        'if latest is None and latest["level"] == "high":',
    ),
    "M11": Mutant(
        "ROR",
        incident_priority,
        'if latest is not None and latest["level"] == "high":',
        'if latest is not None and latest["level"] != "high":',
    ),
    "M12": Mutant(
        "ROR",
        incident_priority,
        'if other["road_id"] == incident["road_id"]',
        'if other["road_id"] != incident["road_id"]',
    ),
}


class IncidentPriorityMutationTest(unittest.TestCase):

    def test_low_both(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Kills: M1 (UOI), M3 (AOR), M5 (ROR), M6 (AOR), M7 (ROR), M8 (ROR), M9
        #   (ROR), M10 (ROR), M11 (ROR), M12 (ROR)
        data = sample(
            traffic=[record("R1", "high")],
            incidents=[incident("N1"), incident("N2")],
        )
        # Expected: "high"
        # Actual: "high"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "high")
        mutants = {
            name: MUTANTS[name]
            for name in [
                "M1",
                "M3",
                "M5",
                "M6",
                "M7",
                "M8",
                "M9",
                "M10",
                "M11",
                "M12",
            ]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: incident_priority(
                    sample(
                        traffic=[record("R1", "high")],
                        incidents=[incident("N1"), incident("N2")],
                    ),
                    "N1",
                ),
            ),
            [],
        )

    def test_low(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Kills: M2 (COR), M4 (ROR)
        data = sample(traffic=[], incidents=[incident("N1")])
        # Expected: "low"
        # Actual: "low"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "low")
        mutants = {name: MUTANTS[name] for name in ["M2", "M4"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: incident_priority(
                    sample(traffic=[], incidents=[incident("N1")]), "N1"
                ),
            ),
            [],
        )

    def test_resolved(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Kills: M1 (UOI)
        data = sample(incidents=[incident("N1", active=False)])
        # Expected: "none"
        # Actual: "none"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "none")
        mutants = {name: MUTANTS[name] for name in ["M1"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: incident_priority(
                    sample(incidents=[incident("N1", active=False)]), "N1"
                ),
            ),
            [],
        )

    def test_medium(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Kills: M1 (UOI), M2 (COR), M4 (ROR), M7 (ROR), M8 (ROR), M10 (ROR)
        data = sample(
            traffic=[], incidents=[incident("N1", severity="medium")]
        )
        # Expected: "medium"
        # Actual: "medium"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "medium")
        mutants = {
            name: MUTANTS[name]
            for name in ["M1", "M2", "M4", "M7", "M8", "M10"]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: incident_priority(
                    sample(
                        traffic=[],
                        incidents=[incident("N1", severity="medium")],
                    ),
                    "N1",
                ),
            ),
            [],
        )

    def test_high_other(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Kills: M1 (UOI), M2 (COR), M5 (ROR), M6 (AOR), M7 (ROR), M8 (ROR), M9
        #   (ROR), M10 (ROR), M12 (ROR)
        data = sample(
            traffic=[],
            incidents=[incident("N1", severity="high"), incident("N2")],
        )
        # Expected: "critical"
        # Actual: "critical"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "critical")
        mutants = {
            name: MUTANTS[name]
            for name in [
                "M1",
                "M2",
                "M5",
                "M6",
                "M7",
                "M8",
                "M9",
                "M10",
                "M12",
            ]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: incident_priority(
                    sample(
                        traffic=[],
                        incidents=[
                            incident("N1", severity="high"),
                            incident("N2"),
                        ],
                    ),
                    "N1",
                ),
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

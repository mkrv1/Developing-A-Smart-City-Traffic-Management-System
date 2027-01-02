"""White-box testing, mutation testing.

Function: traffic_app.incidents.incident_summary
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 4, killed: 4, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 4 / 4 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import incident, sample
from traffic_app.incidents import incident_summary


MUTANTS = {
    "M1": Mutant(
        "UOI",
        incident_summary,
        'if incident["active"]:',
        'if not incident["active"]:',
    ),
    "M2": Mutant("AOR", incident_summary, "active += 1", "active -= 1"),
    "M3": Mutant(
        "AOR",
        incident_summary,
        'by_severity[incident["severity"]] += 1',
        'by_severity[incident["severity"]] -= 1',
    ),
    "M4": Mutant(
        "AOR",
        incident_summary,
        '"resolved": len(incidents) - active,',
        '"resolved": len(incidents) + active,',
    ),
}


class IncidentSummaryMutationTest(unittest.TestCase):

    def test_active(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Kills: M1 (UOI), M2 (AOR), M3 (AOR), M4 (AOR)
        data = sample(incidents=[incident("N1", "R3", "high")])
        # Expected: result["active_by_severity"]["high"] is 1
        # Actual: result["active_by_severity"]["high"] is 1
        result = incident_summary(data)
        self.assertEqual(result["active_by_severity"]["high"], 1)
        self.assertEqual(result["roads_affected"], ["R3"])
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M3", "M4"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: incident_summary(
                    sample(incidents=[incident("N1", "R3", "high")])
                ),
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

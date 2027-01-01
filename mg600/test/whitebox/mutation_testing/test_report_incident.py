"""White-box testing, mutation testing.

Function: traffic_app.incidents.report_incident
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 2, killed: 2, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 2 / 2 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import sample
from traffic_app.incidents import report_incident


MUTANTS = {
    "M1": Mutant(
        "SVR",
        report_incident,
        '"road_id": road_id,',
        '"road_id": incident_id,',
    ),
    "M2": Mutant(
        "UOI", report_incident, '"active": True,', '"active": not True,'
    ),
}


class ReportIncidentMutationTest(unittest.TestCase):

    def test_reported(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Kills: M1 (SVR), M2 (UOI)
        data = sample()
        # Expected: result["id"] is "N7"
        # Actual: result["id"] is "N7"
        result = report_incident(data, "N7", "R1", "Fallen tree", "low")
        self.assertEqual(result["id"], "N7")
        self.assertEqual(data["incidents"][-1], result)
        mutants = {name: MUTANTS[name] for name in ["M1", "M2"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: report_incident(
                    sample(), "N7", "R1", "Fallen tree", "low"
                ),
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

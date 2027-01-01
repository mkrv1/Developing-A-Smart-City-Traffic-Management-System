"""White-box testing, mutation testing.

Function: traffic_app.incidents.list_incidents
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 1, killed: 1, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 1 / 1 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import incident, sample
from traffic_app.incidents import list_incidents


MUTANTS = {
    "M1": Mutant(
        "UOI",
        list_incidents,
        'data.get("incidents", []), key=lambda incident: incident["id"]',
        'data.get("incidents", []), key=lambda incident: not incident["id"]',
    ),
}


class ListIncidentsMutationTest(unittest.TestCase):

    def test_only_path(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.list_incidents
        # Kills: M1 (UOI)
        data = sample(incidents=[incident("N2"), incident("N1")])
        # Expected: IDs ["N1", "N2"]
        # Actual: IDs ["N1", "N2"]
        result = list_incidents(data)
        self.assertEqual([item["id"] for item in result], ["N1", "N2"])
        mutants = {name: MUTANTS[name] for name in ["M1"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: list_incidents(
                    sample(incidents=[incident("N2"), incident("N1")])
                ),
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

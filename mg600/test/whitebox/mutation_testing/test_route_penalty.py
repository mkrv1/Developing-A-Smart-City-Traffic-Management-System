"""White-box testing, mutation testing.

Function: traffic_app.incidents.route_penalty
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 4, killed: 4, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 4 / 4 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import incident, sample
from traffic_app.incidents import route_penalty


MUTANTS = {
    "M1": Mutant(
        "ROR",
        route_penalty,
        "if find_road(data, road_id) is None:",
        "if find_road(data, road_id) is not None:",
    ),
    "M2": Mutant(
        "AOR",
        route_penalty,
        'penalty += SEVERITY_PENALTIES[incident["severity"]]',
        'penalty -= SEVERITY_PENALTIES[incident["severity"]]',
    ),
    "M3": Mutant(
        "ROR",
        route_penalty,
        'if incident["road_id"] != road_id:',
        'if incident["road_id"] == road_id:',
    ),
    "M4": Mutant(
        "ROR",
        route_penalty,
        'if incident["severity"] == "high":',
        'if incident["severity"] != "high":',
    ),
}


class RoutePenaltyMutationTest(unittest.TestCase):

    def test_penalty(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Kills: M1 (ROR), M2 (AOR), M3 (ROR), M4 (ROR)
        data = sample(incidents=[incident("N1", "R1", "medium")])
        # Expected: 1.0
        # Actual: 1.0
        result = route_penalty(data, "R1")
        self.assertEqual(result, 1.0)
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M3", "M4"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: route_penalty(
                    sample(incidents=[incident("N1", "R1", "medium")]), "R1"
                ),
            ),
            [],
        )

    def test_high(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Kills: M1 (ROR), M3 (ROR), M4 (ROR)
        data = sample()
        # Expected: None
        # Actual: None
        result = route_penalty(data, "R4")
        self.assertIsNone(result)
        mutants = {name: MUTANTS[name] for name in ["M1", "M3", "M4"]}
        self.assertEqual(
            survivors(mutants, lambda: route_penalty(sample(), "R4")), []
        )

    def test_no_road(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Kills: M1 (ROR)
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            route_penalty(data, "R8")
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M1"]}
        self.assertEqual(
            survivors(mutants, lambda: route_penalty(sample(), "R8")), []
        )


if __name__ == "__main__":
    unittest.main()

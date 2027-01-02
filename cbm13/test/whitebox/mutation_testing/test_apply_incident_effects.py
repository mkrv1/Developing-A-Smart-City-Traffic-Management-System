"""White-box testing, mutation testing.

Function: traffic_app.traffic.apply_incident_effects
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 5, killed: 5, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 5 / 5 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import sample
from traffic_app.traffic import apply_incident_effects


MUTANTS = {
    "M1": Mutant(
        "ROR",
        apply_incident_effects,
        "if latest is None:",
        "if latest is not None:",
    ),
    "M2": Mutant(
        "COR",
        apply_incident_effects,
        'if incident["road_id"] == road_id and incident["active"]:',
        'if incident["road_id"] == road_id or incident["active"]:',
    ),
    "M3": Mutant("AOR", apply_incident_effects, "extra += 1", "extra -= 1"),
    "M4": Mutant(
        "AOR",
        apply_incident_effects,
        "score = min(base + extra, MAX_CONGESTION_SCORE)",
        "score = min(base - extra, MAX_CONGESTION_SCORE)",
    ),
    "M5": Mutant(
        "ROR",
        apply_incident_effects,
        'if incident["road_id"] == road_id and incident["active"]:',
        'if incident["road_id"] != road_id and incident["active"]:',
    ),
}


class ApplyIncidentEffectsMutationTest(unittest.TestCase):

    def test_medium_one_incident(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Kills: M1 (ROR), M2 (COR), M3 (AOR), M4 (AOR), M5 (ROR)
        data = sample()
        # Expected: {"road_id": "R1", "base": 2, "extra": 1, "score": 3}
        # Actual: {"road_id": "R1", "base": 2, "extra": 1, "score": 3}
        result = apply_incident_effects(data, "R1")
        self.assertEqual(
            result, {"road_id": "R1", "base": 2, "extra": 1, "score": 3}
        )
        mutants = {
            name: MUTANTS[name] for name in ["M1", "M2", "M3", "M4", "M5"]
        }
        self.assertEqual(
            survivors(mutants, lambda: apply_incident_effects(sample(), "R1")),
            [],
        )

    def test_no_data(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Kills: M1 (ROR)
        data = sample(traffic=[], incidents=[])
        # Expected: {"road_id": "R1", "base": 0, "extra": 0, "score": 0}
        # Actual: {"road_id": "R1", "base": 0, "extra": 0, "score": 0}
        result = apply_incident_effects(data, "R1")
        self.assertEqual(
            result, {"road_id": "R1", "base": 0, "extra": 0, "score": 0}
        )
        mutants = {name: MUTANTS[name] for name in ["M1"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: apply_incident_effects(
                    sample(traffic=[], incidents=[]), "R1"
                ),
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

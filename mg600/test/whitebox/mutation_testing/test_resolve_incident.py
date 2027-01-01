"""White-box testing, mutation testing.

Function: traffic_app.incidents.resolve_incident
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 2, killed: 2, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 2 / 2 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import incident, sample
from traffic_app.incidents import _find_incident, resolve_incident


MUTANTS = {
    "M1": Mutant(
        "UOI",
        resolve_incident,
        'if not incident["active"]:',
        'if incident["active"]:',
    ),
    "M2": Mutant(
        "ROR",
        _find_incident,
        'if incident["id"] == incident_id:',
        'if incident["id"] != incident_id:',
    ),
}


class ResolveIncidentMutationTest(unittest.TestCase):

    def test_resolved_before(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Kills: M1 (UOI), M2 (ROR)
        data = sample(incidents=[incident("N1", active=False)])
        # Expected: ValueError containing "already resolved"
        # Actual: ValueError: Incident N1 is already resolved.
        with self.assertRaisesRegex(ValueError, "already resolved"):
            resolve_incident(data, "N1")
        # Nothing was changed.
        self.assertEqual(
            data, sample(incidents=[incident("N1", active=False)])
        )
        mutants = {name: MUTANTS[name] for name in ["M1", "M2"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: resolve_incident(
                    sample(incidents=[incident("N1", active=False)]), "N1"
                ),
            ),
            [],
        )

    def test_resolved_now(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Kills: M1 (UOI), M2 (ROR)
        data = sample(incidents=[incident("N1")])
        # Expected: result["active"] is False
        # Actual: result["active"] is False
        result = resolve_incident(data, "N1")
        self.assertFalse(result["active"])
        mutants = {name: MUTANTS[name] for name in ["M1", "M2"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: resolve_incident(
                    sample(incidents=[incident("N1")]), "N1"
                ),
            ),
            [],
        )

    def test_missing(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Kills: M2 (ROR)
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Incident N8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            resolve_incident(data, "N8")
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M2"]}
        self.assertEqual(
            survivors(mutants, lambda: resolve_incident(sample(), "N8")), []
        )


if __name__ == "__main__":
    unittest.main()

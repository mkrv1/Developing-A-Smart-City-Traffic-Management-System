"""White-box testing, mutation testing.

Function: traffic_app.incidents.validate_incident
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 14, killed: 14, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 14 / 14 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import incident, sample
from traffic_app.incidents import validate_incident


MUTANTS = {
    "M1": Mutant(
        "UOI",
        validate_incident,
        "if not isinstance(incident, dict):",
        "if isinstance(incident, dict):",
    ),
    "M2": Mutant("UOI", validate_incident, "if missing:", "if not missing:"),
    "M3": Mutant(
        "UOI",
        validate_incident,
        'if not isinstance(incident["description"], str):',
        'if isinstance(incident["description"], str):',
    ),
    "M4": Mutant(
        "UOI",
        validate_incident,
        'if not isinstance(incident["active"], bool):',
        'if isinstance(incident["active"], bool):',
    ),
    "M5": Mutant("UOI", validate_incident, "return True", "return not True"),
    "M6": Mutant(
        "COR",
        validate_incident,
        'if not isinstance(incident["id"], str) or not incident["id"].strip():',
        'if not isinstance(incident["id"], str) and not incident["id"].strip():',
    ),
    "M7": Mutant(
        "ROR",
        validate_incident,
        'if find_road(data, incident["road_id"]) is None:',
        'if find_road(data, incident["road_id"]) is not None:',
    ),
    "M8": Mutant(
        "ROR",
        validate_incident,
        'if incident["severity"] not in SEVERITIES:',
        'if incident["severity"] in SEVERITIES:',
    ),
    "M9": Mutant(
        "ROR",
        validate_incident,
        '<= len(incident["description"].strip())',
        '< len(incident["description"].strip())',
    ),
    "M10": Mutant(
        "ROR",
        validate_incident,
        '<= len(incident["description"].strip())',
        '> len(incident["description"].strip())',
    ),
    "M11": Mutant(
        "ROR", validate_incident, "<= MAX_DESCRIPTION", "< MAX_DESCRIPTION"
    ),
    "M12": Mutant(
        "ROR", validate_incident, "<= MAX_DESCRIPTION", "> MAX_DESCRIPTION"
    ),
    "M13": Mutant(
        "ROR",
        validate_incident,
        "missing = [field for field in INCIDENT_FIELDS if field not in incident]",
        "missing = [field for field in INCIDENT_FIELDS if field in incident]",
    ),
    "M14": Mutant(
        "ROR",
        validate_incident,
        'other["id"] == incident["id"] for other in data.get("incidents", [])',
        'other["id"] != incident["id"] for other in data.get("incidents", [])',
    ),
}


class ValidateIncidentMutationTest(unittest.TestCase):

    def test_description_minimum(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Kills: M1 (UOI), M2 (UOI), M3 (UOI), M4 (UOI), M5 (UOI), M7 (ROR), M8
        #   (ROR), M9 (ROR), M10 (ROR), M12 (ROR), M13 (ROR), M14 (ROR)
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_incident(
            data, dict(incident("N5"), description="Crash")
        )
        self.assertTrue(result)
        mutants = {
            name: MUTANTS[name]
            for name in [
                "M1",
                "M2",
                "M3",
                "M4",
                "M5",
                "M7",
                "M8",
                "M9",
                "M10",
                "M12",
                "M13",
                "M14",
            ]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: validate_incident(
                    sample(), dict(incident("N5"), description="Crash")
                ),
            ),
            [],
        )

    def test_bad_id(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Kills: M6 (COR)
        data = sample()
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Incident ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            validate_incident(data, incident(5))
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M6"]}
        self.assertEqual(
            survivors(
                mutants, lambda: validate_incident(sample(), incident(5))
            ),
            [],
        )

    def test_description_maximum(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Kills: M11 (ROR)
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_incident(
            data, dict(incident("N5"), description="x" * 200)
        )
        self.assertTrue(result)
        mutants = {name: MUTANTS[name] for name in ["M11"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: validate_incident(
                    sample(), dict(incident("N5"), description="x" * 200)
                ),
            ),
            [],
        )

    def test_not_dict(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Kills: M1 (UOI)
        data = sample()
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Incident must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            validate_incident(data, [])
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M1"]}
        self.assertEqual(
            survivors(mutants, lambda: validate_incident(sample(), [])), []
        )

    def test_missing(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Kills: M1 (UOI), M2 (UOI), M13 (ROR)
        data = sample()
        # Expected: ValueError containing "missing: id, road_id, description,
        #   severity, active"
        # Actual: ValueError: Incident is missing: id, road_id, description,
        #   severity, active.
        with self.assertRaisesRegex(
            ValueError, "missing: id, road_id, description, severity, active"
        ):
            validate_incident(data, {})
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M13"]}
        self.assertEqual(
            survivors(mutants, lambda: validate_incident(sample(), {})), []
        )

    def test_duplicate(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Kills: M1 (UOI), M2 (UOI), M13 (ROR)
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Incident N3 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            validate_incident(data, incident("N3"))
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M13"]}
        self.assertEqual(
            survivors(
                mutants, lambda: validate_incident(sample(), incident("N3"))
            ),
            [],
        )

    def test_no_road(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Kills: M1 (UOI), M2 (UOI), M7 (ROR), M13 (ROR), M14 (ROR)
        data = sample()
        # Expected: ValueError containing "Road R8 does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "Road R8 does not exist"):
            validate_incident(data, incident("N6", "R8"))
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {
            name: MUTANTS[name] for name in ["M1", "M2", "M7", "M13", "M14"]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: validate_incident(sample(), incident("N6", "R8")),
            ),
            [],
        )

    def test_description_type(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Kills: M1 (UOI), M2 (UOI), M3 (UOI), M7 (ROR), M13 (ROR), M14 (ROR)
        data = sample()
        # Expected: ValueError containing "must be text"
        # Actual: ValueError: Description must be text.
        with self.assertRaisesRegex(ValueError, "must be text"):
            validate_incident(data, dict(incident("N6"), description=None))
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {
            name: MUTANTS[name]
            for name in ["M1", "M2", "M3", "M7", "M13", "M14"]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: validate_incident(
                    sample(), dict(incident("N6"), description=None)
                ),
            ),
            [],
        )

    def test_description_length(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Kills: M1 (UOI), M2 (UOI), M3 (UOI), M7 (ROR), M10 (ROR), M13 (ROR),
        #   M14 (ROR)
        data = sample()
        # Expected: ValueError containing "5 to 200"
        # Actual: ValueError: Description must be 5 to 200 characters.
        with self.assertRaisesRegex(ValueError, "5 to 200"):
            validate_incident(data, dict(incident("N6"), description=""))
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {
            name: MUTANTS[name]
            for name in ["M1", "M2", "M3", "M7", "M10", "M13", "M14"]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: validate_incident(
                    sample(), dict(incident("N6"), description="")
                ),
            ),
            [],
        )

    def test_bad_severity(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Kills: M1 (UOI), M2 (UOI), M3 (UOI), M7 (ROR), M8 (ROR), M10 (ROR),
        #   M12 (ROR), M13 (ROR), M14 (ROR)
        data = sample()
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Severity must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            validate_incident(data, incident("N6", severity="HIGH"))
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {
            name: MUTANTS[name]
            for name in [
                "M1",
                "M2",
                "M3",
                "M7",
                "M8",
                "M10",
                "M12",
                "M13",
                "M14",
            ]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: validate_incident(
                    sample(), incident("N6", severity="HIGH")
                ),
            ),
            [],
        )

    def test_bad_active(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Kills: M1 (UOI), M2 (UOI), M3 (UOI), M4 (UOI), M7 (ROR), M8 (ROR),
        #   M10 (ROR), M12 (ROR), M13 (ROR), M14 (ROR)
        data = sample()
        # Expected: ValueError containing "True or False"
        # Actual: ValueError: Active must be True or False.
        with self.assertRaisesRegex(ValueError, "True or False"):
            validate_incident(data, incident("N6", active=1))
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {
            name: MUTANTS[name]
            for name in [
                "M1",
                "M2",
                "M3",
                "M4",
                "M7",
                "M8",
                "M10",
                "M12",
                "M13",
                "M14",
            ]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: validate_incident(sample(), incident("N6", active=1)),
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

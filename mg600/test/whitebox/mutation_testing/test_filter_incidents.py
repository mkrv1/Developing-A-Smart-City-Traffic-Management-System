"""White-box testing, mutation testing.

Function: traffic_app.incidents.filter_incidents
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 13, killed: 13, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 13 / 13 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import incident, sample
from traffic_app.incidents import filter_incidents


MUTANTS = {
    "M1": Mutant(
        "COR",
        filter_incidents,
        "if severity is not None and severity not in SEVERITIES:",
        "if severity is not None or severity not in SEVERITIES:",
    ),
    "M2": Mutant(
        "ROR",
        filter_incidents,
        "if severity is not None and severity not in SEVERITIES:",
        "if severity is None and severity not in SEVERITIES:",
    ),
    "M3": Mutant(
        "SVR",
        filter_incidents,
        "if severity is not None and severity not in SEVERITIES:",
        "if road_id is not None and severity not in SEVERITIES:",
    ),
    "M4": Mutant(
        "ROR",
        filter_incidents,
        "if severity is not None and severity not in SEVERITIES:",
        "if severity is not None and severity in SEVERITIES:",
    ),
    "M5": Mutant(
        "SVR",
        filter_incidents,
        "if severity is not None and severity not in SEVERITIES:",
        "if severity is not None and road_id not in SEVERITIES:",
    ),
    "M6": Mutant(
        "COR",
        filter_incidents,
        'if road_id is not None and incident["road_id"] != road_id:',
        'if road_id is not None or incident["road_id"] != road_id:',
    ),
    "M7": Mutant(
        "COR",
        filter_incidents,
        'if severity is not None and incident["severity"] != severity:',
        'if severity is not None or incident["severity"] != severity:',
    ),
    "M8": Mutant(
        "ROR",
        filter_incidents,
        'if road_id is not None and incident["road_id"] != road_id:',
        'if road_id is None and incident["road_id"] != road_id:',
    ),
    "M9": Mutant(
        "ROR",
        filter_incidents,
        'if road_id is not None and incident["road_id"] != road_id:',
        'if road_id is not None and incident["road_id"] == road_id:',
    ),
    "M10": Mutant(
        "ROR",
        filter_incidents,
        'if severity is not None and incident["severity"] != severity:',
        'if severity is None and incident["severity"] != severity:',
    ),
    "M11": Mutant(
        "SVR",
        filter_incidents,
        'if severity is not None and incident["severity"] != severity:',
        'if road_id is not None and incident["severity"] != severity:',
    ),
    "M12": Mutant(
        "ROR",
        filter_incidents,
        'if severity is not None and incident["severity"] != severity:',
        'if severity is not None and incident["severity"] == severity:',
    ),
    "M13": Mutant(
        "SVR",
        filter_incidents,
        'if severity is not None and incident["severity"] != severity:',
        'if severity is not None and incident["severity"] != road_id:',
    ),
}


class FilterIncidentsMutationTest(unittest.TestCase):

    def test_by_severity(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Kills: M1 (COR), M4 (ROR), M5 (SVR), M6 (COR), M7 (COR), M8 (ROR),
        #   M10 (ROR), M11 (SVR), M12 (ROR), M13 (SVR)
        data = sample()
        # Expected: IDs ["N3", "N4"]
        # Actual: IDs ["N3", "N4"]
        result = filter_incidents(data, severity="low")
        self.assertEqual([item["id"] for item in result], ["N3", "N4"])
        mutants = {
            name: MUTANTS[name]
            for name in [
                "M1",
                "M4",
                "M5",
                "M6",
                "M7",
                "M8",
                "M10",
                "M11",
                "M12",
                "M13",
            ]
        }
        self.assertEqual(
            survivors(
                mutants, lambda: filter_incidents(sample(), severity="low")
            ),
            [],
        )

    def test_other_road(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Kills: M2 (ROR), M3 (SVR), M9 (ROR)
        data = sample(incidents=[incident("N1", "R1")])
        # Expected: []
        # Actual: []
        result = filter_incidents(data, "R2")
        self.assertEqual(result, [])
        mutants = {name: MUTANTS[name] for name in ["M2", "M3", "M9"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: filter_incidents(
                    sample(incidents=[incident("N1", "R1")]), "R2"
                ),
            ),
            [],
        )

    def test_bad_severity(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Kills: M2 (ROR), M3 (SVR), M4 (ROR)
        data = sample()
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Severity must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            filter_incidents(data, severity="")
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M2", "M3", "M4"]}
        self.assertEqual(
            survivors(
                mutants, lambda: filter_incidents(sample(), severity="")
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

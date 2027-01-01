"""White-box testing, symbolic execution.

Function: traffic_app.incidents.validate_incident
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] incident is not a dict
    [2] a field is missing
    [3] the ID is not non-empty text
    [4] another incident has this ID
    [5] the road does not exist
    [6] the description is not text
    [7] the trimmed description is not 5 to 200 characters
    [8] the severity is not in SEVERITIES
    [9] active is not True or False

Symbolic execution tree:
    [1]?
      yes:
        => path not_dict
      no:
        [2]?
          yes:
            => path missing
          no:
            [3]?
              yes:
                => path bad_id
              no:
                [4]?
                  yes:
                    => path duplicate
                  no:
                    [5]?
                      yes:
                        => path no_road
                      no:
                        [6]?
                          yes:
                            => path description_type
                          no:
                            [7]?
                              yes:
                                => path description_length
                              no:
                                [8]?
                                  yes:
                                    => path bad_severity
                                  no:
                                    [9]?
                                      yes:
                                        => path bad_active
                                      no:
                                        => path valid
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import incident, sample, trace_path
from traffic_app.incidents import validate_incident


SYMBOLS = {
    "is_dict": "Bool",
    "has_all_fields": "Bool",
    "incident_id": "String",
    "road_id": "String",
    "is_text": "Bool",
    "length": "Int",
    "severity": "String",
    "is_bool": "Bool",
}
DOMAIN = [
    "Or(Length(incident_id) == 0, is_id(incident_id))",
    "is_id(road_id)",
    "length >= 0",
    "length <= 250",
    "is_word(severity)",
]
CONDITIONS = {
    1: "Not(is_dict)",
    2: "Not(has_all_fields)",
    3: "Length(incident_id) == 0",
    4: "known_incident(incident_id)",
    5: "Not(known_road(road_id))",
    6: "Not(is_text)",
    7: "Or(length < 5, length > 200)",
    8: 'Not(one_of(severity, "low", "medium", "high"))',
    9: "Not(is_bool)",
}
PATHS = {
    "not_dict": [1],
    "missing": [-1, 2],
    "bad_id": [-1, -2, 3],
    "duplicate": [-1, -2, -3, 4],
    "no_road": [-1, -2, -3, -4, 5],
    "description_type": [-1, -2, -3, -4, -5, 6],
    "description_length": [-1, -2, -3, -4, -5, -6, 7],
    "bad_severity": [-1, -2, -3, -4, -5, -6, -7, 8],
    "bad_active": [-1, -2, -3, -4, -5, -6, -7, -8, 9],
    "valid": [-1, -2, -3, -4, -5, -6, -7, -8, -9],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(
    is_dict,
    has_all_fields,
    incident_id,
    road_id,
    is_text,
    length,
    severity,
    is_bool,
):
    """Build the inputs from the symbols and call the function."""
    data = sample()
    new = incident(incident_id, road_id, severity)
    new["description"] = "x" * length if is_text else None
    new["active"] = True if is_bool else "yes"
    if not has_all_fields:
        del new["severity"]
    return validate_incident(data, new if is_dict else list(new))


class ValidateIncidentSymbolicExecutionTest(unittest.TestCase):

    def test_not_dict(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Path condition: [1]
        # z3 solution: is_dict = False, has_all_fields = False, incident_id =
        #   "", road_id = "0", is_text = False, length = 0, severity = "a",
        #   is_bool = False
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Incident must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            run(
                is_dict=False,
                has_all_fields=False,
                incident_id="",
                road_id="0",
                is_text=False,
                length=0,
                severity="a",
                is_bool=False,
            )

    def test_missing(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Path condition: NOT [1] AND [2]
        # z3 solution: is_dict = True, has_all_fields = False, incident_id =
        #   "", road_id = "0", is_text = False, length = 0, severity = "a",
        #   is_bool = False
        # Expected: ValueError containing "missing: severity"
        # Actual: ValueError: Incident is missing: severity.
        with self.assertRaisesRegex(ValueError, "missing: severity"):
            run(
                is_dict=True,
                has_all_fields=False,
                incident_id="",
                road_id="0",
                is_text=False,
                length=0,
                severity="a",
                is_bool=False,
            )

    def test_bad_id(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # z3 solution: is_dict = True, has_all_fields = True, incident_id = "",
        #   road_id = "0", is_text = False, length = 0, severity = "a", is_bool
        #   = False
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Incident ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            run(
                is_dict=True,
                has_all_fields=True,
                incident_id="",
                road_id="0",
                is_text=False,
                length=0,
                severity="a",
                is_bool=False,
            )

    def test_duplicate(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4]
        # z3 solution: is_dict = True, has_all_fields = True, incident_id =
        #   "N1", road_id = "0", is_text = False, length = 0, severity = "a",
        #   is_bool = False
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Incident N1 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            run(
                is_dict=True,
                has_all_fields=True,
                incident_id="N1",
                road_id="0",
                is_text=False,
                length=0,
                severity="a",
                is_bool=False,
            )

    def test_no_road(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND [5]
        # z3 solution: is_dict = True, has_all_fields = True, incident_id =
        #   "N", road_id = "R", is_text = False, length = 0, severity = "a",
        #   is_bool = False
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(
                is_dict=True,
                has_all_fields=True,
                incident_id="N",
                road_id="R",
                is_text=False,
                length=0,
                severity="a",
                is_bool=False,
            )

    def test_description_type(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [5] AND [6]
        # z3 solution: is_dict = True, has_all_fields = True, incident_id =
        #   "N", road_id = "R1", is_text = False, length = 0, severity = "a",
        #   is_bool = False
        # Expected: ValueError containing "must be text"
        # Actual: ValueError: Description must be text.
        with self.assertRaisesRegex(ValueError, "must be text"):
            run(
                is_dict=True,
                has_all_fields=True,
                incident_id="N",
                road_id="R1",
                is_text=False,
                length=0,
                severity="a",
                is_bool=False,
            )

    def test_description_length(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [5] AND NOT [6] AND [7]
        # z3 solution: is_dict = True, has_all_fields = True, incident_id =
        #   "N", road_id = "R1", is_text = True, length = 0, severity = "a",
        #   is_bool = False
        # Expected: ValueError containing "5 to 200"
        # Actual: ValueError: Description must be 5 to 200 characters.
        with self.assertRaisesRegex(ValueError, "5 to 200"):
            run(
                is_dict=True,
                has_all_fields=True,
                incident_id="N",
                road_id="R1",
                is_text=True,
                length=0,
                severity="a",
                is_bool=False,
            )

    def test_bad_severity(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [5] AND NOT [6] AND NOT [7] AND [8]
        # z3 solution: is_dict = True, has_all_fields = True, incident_id =
        #   "N", road_id = "R1", is_text = True, length = 5, severity = "m",
        #   is_bool = False
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Severity must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            run(
                is_dict=True,
                has_all_fields=True,
                incident_id="N",
                road_id="R1",
                is_text=True,
                length=5,
                severity="m",
                is_bool=False,
            )

    def test_bad_active(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [5] AND NOT [6] AND NOT [7] AND NOT [8] AND [9]
        # z3 solution: is_dict = True, has_all_fields = True, incident_id =
        #   "N", road_id = "R1", is_text = True, length = 5, severity = "high",
        #   is_bool = False
        # Expected: ValueError containing "True or False"
        # Actual: ValueError: Active must be True or False.
        with self.assertRaisesRegex(ValueError, "True or False"):
            run(
                is_dict=True,
                has_all_fields=True,
                incident_id="N",
                road_id="R1",
                is_text=True,
                length=5,
                severity="high",
                is_bool=False,
            )

    def test_valid(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [5] AND NOT [6] AND NOT [7] AND NOT [8] AND NOT [9]
        # z3 solution: is_dict = True, has_all_fields = True, incident_id =
        #   "N", road_id = "R1", is_text = True, length = 5, severity =
        #   "medium", is_bool = True
        # Expected: True
        # Actual: True
        result = run(
            is_dict=True,
            has_all_fields=True,
            incident_id="N",
            road_id="R1",
            is_text=True,
            length=5,
            severity="medium",
            is_bool=True,
        )
        self.assertTrue(result)

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Expected: z3 solves all 10 path conditions, the solved inputs take 10
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 10 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(validate_incident, lambda: run(**values)))
        self.assertEqual(len(traces), 10)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()

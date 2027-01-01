"""White-box testing, mutation testing.

Function: traffic_app.roads.validate_road
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 18, killed: 18, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 18 / 18 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import road, sample
from traffic_app.roads import _is_number, validate_road


MUTANTS = {
    "M1": Mutant(
        "UOI",
        validate_road,
        "if not isinstance(road, dict):",
        "if isinstance(road, dict):",
    ),
    "M2": Mutant("UOI", validate_road, "if missing:", "if not missing:"),
    "M3": Mutant(
        "UOI",
        validate_road,
        'if not _is_text(road["id"]):',
        'if _is_text(road["id"]):',
    ),
    "M4": Mutant(
        "UOI",
        validate_road,
        'if not _is_text(road["name"]):',
        'if _is_text(road["name"]):',
    ),
    "M5": Mutant(
        "UOI",
        validate_road,
        'if not _is_number(road["distance"]):',
        'if _is_number(road["distance"]):',
    ),
    "M6": Mutant(
        "UOI",
        validate_road,
        'if not 0 < road["distance"] <= MAX_DISTANCE_KM:',
        'if 0 < road["distance"] <= MAX_DISTANCE_KM:',
    ),
    "M7": Mutant(
        "UOI",
        validate_road,
        'if any(other["id"] == road["id"] for other in data.get("roads", [])):',
        'if not any(other["id"] == road["id"] for other in data.get("roads", [])):',
    ),
    "M8": Mutant("UOI", validate_road, "return True", "return not True"),
    "M9": Mutant(
        "ROR",
        validate_road,
        'if road["start"] == road["end"]:',
        'if road["start"] != road["end"]:',
    ),
    "M10": Mutant(
        "UOI",
        validate_road,
        "if not _intersection_exists(data, road[key]):",
        "if _intersection_exists(data, road[key]):",
    ),
    "M11": Mutant(
        "ROR",
        validate_road,
        'if not 0 < road["distance"] <= MAX_DISTANCE_KM:',
        'if not 0 <= road["distance"] <= MAX_DISTANCE_KM:',
    ),
    "M12": Mutant(
        "ROR",
        validate_road,
        'if not 0 < road["distance"] <= MAX_DISTANCE_KM:',
        'if not 0 > road["distance"] <= MAX_DISTANCE_KM:',
    ),
    "M13": Mutant(
        "ABS",
        validate_road,
        'if not 0 < road["distance"] <= MAX_DISTANCE_KM:',
        'if not 0 < abs(road["distance"]) <= MAX_DISTANCE_KM:',
    ),
    "M14": Mutant(
        "ROR",
        validate_road,
        'if not 0 < road["distance"] <= MAX_DISTANCE_KM:',
        'if not 0 < road["distance"] < MAX_DISTANCE_KM:',
    ),
    "M15": Mutant(
        "ROR",
        validate_road,
        'if not 0 < road["distance"] <= MAX_DISTANCE_KM:',
        'if not 0 < road["distance"] > MAX_DISTANCE_KM:',
    ),
    "M16": Mutant(
        "ROR",
        validate_road,
        "missing = [field for field in ROAD_FIELDS if field not in road]",
        "missing = [field for field in ROAD_FIELDS if field in road]",
    ),
    "M17": Mutant(
        "ROR",
        validate_road,
        'if any(other["id"] == road["id"] for other in data.get("roads", [])):',
        'if any(other["id"] != road["id"] for other in data.get("roads", [])):',
    ),
    "M18": Mutant(
        "COR",
        _is_number,
        "return isinstance(value, (int, float)) and not isinstance(value, bool)",
        "return isinstance(value, (int, float)) or not isinstance(value, bool)",
    ),
}


class ValidateRoadMutationTest(unittest.TestCase):

    def test_distance_maximum(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Kills: M1 (UOI), M2 (UOI), M3 (UOI), M4 (UOI), M5 (UOI), M6 (UOI), M7
        #   (UOI), M8 (UOI), M9 (ROR), M10 (UOI), M12 (ROR), M14 (ROR), M15
        #   (ROR), M16 (ROR), M17 (ROR)
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_road(data, road("R8", distance=100))
        self.assertTrue(result)
        mutants = {
            name: MUTANTS[name]
            for name in [
                "M1",
                "M2",
                "M3",
                "M4",
                "M5",
                "M6",
                "M7",
                "M8",
                "M9",
                "M10",
                "M12",
                "M14",
                "M15",
                "M16",
                "M17",
            ]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: validate_road(sample(), road("R8", distance=100)),
            ),
            [],
        )

    def test_distance_type(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Kills: M18 (COR)
        data = sample()
        # Expected: ValueError containing "must be a number"
        # Actual: ValueError: Distance must be a number.
        with self.assertRaisesRegex(ValueError, "must be a number"):
            validate_road(data, road("R8", distance=None))
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M18"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: validate_road(sample(), road("R8", distance=None)),
            ),
            [],
        )

    def test_distance_range(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Kills: M11 (ROR)
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Distance must be greater than 0 and at most 100
        #   km.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            validate_road(data, road("R8", distance=0))
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M11"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: validate_road(sample(), road("R8", distance=0)),
            ),
            [],
        )

    def test_distance_negative(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Kills: M13 (ABS)
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Distance must be greater than 0 and at most 100
        #   km.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            validate_road(data, road("R8", distance=-1))
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M13"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: validate_road(sample(), road("R8", distance=-1)),
            ),
            [],
        )

    def test_not_dict(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Kills: M1 (UOI)
        data = sample()
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Road must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            validate_road(data, None)
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M1"]}
        self.assertEqual(
            survivors(mutants, lambda: validate_road(sample(), None)), []
        )

    def test_missing_field(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Kills: M1 (UOI), M2 (UOI), M16 (ROR)
        data = sample()
        # Expected: ValueError containing "missing: name, start, end, distance"
        # Actual: ValueError: Road is missing: name, start, end, distance.
        with self.assertRaisesRegex(
            ValueError, "missing: name, start, end, distance"
        ):
            validate_road(data, {"id": "R8"})
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M16"]}
        self.assertEqual(
            survivors(mutants, lambda: validate_road(sample(), {"id": "R8"})),
            [],
        )

    def test_bad_id(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Kills: M1 (UOI), M2 (UOI), M3 (UOI), M16 (ROR)
        data = sample()
        # Expected: ValueError containing "ID must be"
        # Actual: ValueError: Road ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "ID must be"):
            validate_road(data, road(""))
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M3", "M16"]}
        self.assertEqual(
            survivors(mutants, lambda: validate_road(sample(), road(""))), []
        )

    def test_bad_name(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Kills: M1 (UOI), M2 (UOI), M3 (UOI), M4 (UOI), M16 (ROR)
        data = sample()
        # Expected: ValueError containing "name must be"
        # Actual: ValueError: Road name must be non-empty text.
        with self.assertRaisesRegex(ValueError, "name must be"):
            validate_road(data, dict(road("R8"), name=""))
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {
            name: MUTANTS[name] for name in ["M1", "M2", "M3", "M4", "M16"]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: validate_road(sample(), dict(road("R8"), name="")),
            ),
            [],
        )

    def test_same_ends(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Kills: M1 (UOI), M2 (UOI), M3 (UOI), M4 (UOI), M5 (UOI), M6 (UOI), M9
        #   (ROR), M12 (ROR), M15 (ROR), M16 (ROR)
        data = sample()
        # Expected: ValueError containing "two different"
        # Actual: ValueError: A road must connect two different intersections.
        with self.assertRaisesRegex(ValueError, "two different"):
            validate_road(data, road("R8", "I3", "I3"))
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {
            name: MUTANTS[name]
            for name in [
                "M1",
                "M2",
                "M3",
                "M4",
                "M5",
                "M6",
                "M9",
                "M12",
                "M15",
                "M16",
            ]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: validate_road(sample(), road("R8", "I3", "I3")),
            ),
            [],
        )

    def test_no_start(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Kills: M1 (UOI), M2 (UOI), M3 (UOI), M4 (UOI), M5 (UOI), M6 (UOI), M9
        #   (ROR), M10 (UOI), M12 (ROR), M15 (ROR), M16 (ROR)
        data = sample()
        # Expected: ValueError containing "X does not exist"
        # Actual: ValueError: Intersection X does not exist.
        with self.assertRaisesRegex(ValueError, "X does not exist"):
            validate_road(data, road("R8", "X", "I3"))
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {
            name: MUTANTS[name]
            for name in [
                "M1",
                "M2",
                "M3",
                "M4",
                "M5",
                "M6",
                "M9",
                "M10",
                "M12",
                "M15",
                "M16",
            ]
        }
        self.assertEqual(
            survivors(
                mutants, lambda: validate_road(sample(), road("R8", "X", "I3"))
            ),
            [],
        )

    def test_duplicate(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Kills: M1 (UOI), M2 (UOI), M3 (UOI), M4 (UOI), M5 (UOI), M6 (UOI), M7
        #   (UOI), M9 (ROR), M10 (UOI), M12 (ROR), M15 (ROR), M16 (ROR)
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Road R7 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            validate_road(data, road("R7", "I3", "I5"))
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {
            name: MUTANTS[name]
            for name in [
                "M1",
                "M2",
                "M3",
                "M4",
                "M5",
                "M6",
                "M7",
                "M9",
                "M10",
                "M12",
                "M15",
                "M16",
            ]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: validate_road(sample(), road("R7", "I3", "I5")),
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

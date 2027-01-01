"""White-box testing, mutation testing.

Function: traffic_app.roads.filter_roads
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 38, killed: 32, equivalent: 6. Mutation score = killed / (mutants -
equivalent) = 32 / 32 = 100%.

Equivalent mutants, which no test can kill:
    M12: negative limits are rejected before this line.
    M13: negative limits are rejected before this line.
    M29: a stored road distance is never negative.
    M30: negative limits are rejected before this line.
    M36: a stored road distance is never negative.
    M37: negative limits are rejected before this line.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import road, sample
from traffic_app.roads import filter_roads


MUTANTS = {
    "M1": Mutant(
        "COR",
        filter_roads,
        "and max_distance is not None",
        "or max_distance is not None",
    ),
    "M2": Mutant(
        "COR",
        filter_roads,
        "and min_distance > max_distance",
        "or min_distance > max_distance",
    ),
    "M3": Mutant(
        "COR",
        filter_roads,
        "if intersection_id is not None and not _intersection_exists(",
        "if intersection_id is not None or not _intersection_exists(",
    ),
    "M4": Mutant(
        "ROR", filter_roads, "if value is not None:", "if value is None:"
    ),
    "M5": Mutant(
        "UOI",
        filter_roads,
        "if not _is_number(value):",
        "if _is_number(value):",
    ),
    "M6": Mutant(
        "ROR", filter_roads, "min_distance is not None", "min_distance is None"
    ),
    "M7": Mutant(
        "SVR",
        filter_roads,
        "min_distance is not None",
        "max_distance is not None",
    ),
    "M8": Mutant(
        "ROR",
        filter_roads,
        "and max_distance is not None",
        "and max_distance is None",
    ),
    "M9": Mutant(
        "SVR",
        filter_roads,
        "and max_distance is not None",
        "and min_distance is not None",
    ),
    "M10": Mutant(
        "ROR",
        filter_roads,
        "and min_distance > max_distance",
        "and min_distance >= max_distance",
    ),
    "M11": Mutant(
        "ROR",
        filter_roads,
        "and min_distance > max_distance",
        "and min_distance < max_distance",
    ),
    "M12": Mutant(
        "ABS",
        filter_roads,
        "and min_distance > max_distance",
        "and abs(min_distance) > max_distance",
    ),
    "M13": Mutant(
        "ABS",
        filter_roads,
        "and min_distance > max_distance",
        "and min_distance > abs(max_distance)",
    ),
    "M14": Mutant(
        "SVR",
        filter_roads,
        "and min_distance > max_distance",
        "and max_distance > max_distance",
    ),
    "M15": Mutant(
        "SVR",
        filter_roads,
        "and min_distance > max_distance",
        "and min_distance > min_distance",
    ),
    "M16": Mutant(
        "ROR",
        filter_roads,
        "if intersection_id is not None and not _intersection_exists(",
        "if intersection_id is None and not _intersection_exists(",
    ),
    "M17": Mutant(
        "COR",
        filter_roads,
        "if intersection_id is not None and intersection_id not in (",
        "if intersection_id is not None or intersection_id not in (",
    ),
    "M18": Mutant(
        "COR",
        filter_roads,
        'if min_distance is not None and road["distance"] < min_distance:',
        'if min_distance is not None or road["distance"] < min_distance:',
    ),
    "M19": Mutant(
        "COR",
        filter_roads,
        'if max_distance is not None and road["distance"] > max_distance:',
        'if max_distance is not None or road["distance"] > max_distance:',
    ),
    "M20": Mutant("ROR", filter_roads, "if value < 0:", "if value <= 0:"),
    "M21": Mutant("ROR", filter_roads, "if value < 0:", "if value > 0:"),
    "M22": Mutant("ABS", filter_roads, "if value < 0:", "if abs(value) < 0:"),
    "M23": Mutant(
        "ROR",
        filter_roads,
        "if intersection_id is not None and intersection_id not in (",
        "if intersection_id is None and intersection_id not in (",
    ),
    "M24": Mutant(
        "ROR",
        filter_roads,
        "if intersection_id is not None and intersection_id not in (",
        "if intersection_id is not None and intersection_id in (",
    ),
    "M25": Mutant(
        "ROR",
        filter_roads,
        'if min_distance is not None and road["distance"] < min_distance:',
        'if min_distance is None and road["distance"] < min_distance:',
    ),
    "M26": Mutant(
        "SVR",
        filter_roads,
        'if min_distance is not None and road["distance"] < min_distance:',
        'if max_distance is not None and road["distance"] < min_distance:',
    ),
    "M27": Mutant(
        "ROR",
        filter_roads,
        'if min_distance is not None and road["distance"] < min_distance:',
        'if min_distance is not None and road["distance"] <= min_distance:',
    ),
    "M28": Mutant(
        "ROR",
        filter_roads,
        'if min_distance is not None and road["distance"] < min_distance:',
        'if min_distance is not None and road["distance"] > min_distance:',
    ),
    "M29": Mutant(
        "ABS",
        filter_roads,
        'if min_distance is not None and road["distance"] < min_distance:',
        'if min_distance is not None and abs(road["distance"]) < min_distance:',
    ),
    "M30": Mutant(
        "ABS",
        filter_roads,
        'if min_distance is not None and road["distance"] < min_distance:',
        'if min_distance is not None and road["distance"] < abs(min_distance):',
    ),
    "M31": Mutant(
        "SVR",
        filter_roads,
        'if min_distance is not None and road["distance"] < min_distance:',
        'if min_distance is not None and road["distance"] < max_distance:',
    ),
    "M32": Mutant(
        "ROR",
        filter_roads,
        'if max_distance is not None and road["distance"] > max_distance:',
        'if max_distance is None and road["distance"] > max_distance:',
    ),
    "M33": Mutant(
        "SVR",
        filter_roads,
        'if max_distance is not None and road["distance"] > max_distance:',
        'if min_distance is not None and road["distance"] > max_distance:',
    ),
    "M34": Mutant(
        "ROR",
        filter_roads,
        'if max_distance is not None and road["distance"] > max_distance:',
        'if max_distance is not None and road["distance"] >= max_distance:',
    ),
    "M35": Mutant(
        "ROR",
        filter_roads,
        'if max_distance is not None and road["distance"] > max_distance:',
        'if max_distance is not None and road["distance"] < max_distance:',
    ),
    "M36": Mutant(
        "ABS",
        filter_roads,
        'if max_distance is not None and road["distance"] > max_distance:',
        'if max_distance is not None and abs(road["distance"]) > max_distance:',
    ),
    "M37": Mutant(
        "ABS",
        filter_roads,
        'if max_distance is not None and road["distance"] > max_distance:',
        'if max_distance is not None and road["distance"] > abs(max_distance):',
    ),
    "M38": Mutant(
        "SVR",
        filter_roads,
        'if max_distance is not None and road["distance"] > max_distance:',
        'if max_distance is not None and road["distance"] > min_distance:',
    ),
}


class FilterRoadsMutationTest(unittest.TestCase):

    def test_by_minimum(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Kills: M1 (COR), M2 (COR), M3 (COR), M4 (ROR), M5 (UOI), M8 (ROR), M9
        #   (SVR), M16 (ROR), M17 (COR), M18 (COR), M19 (COR), M21 (ROR), M23
        #   (ROR), M25 (ROR), M26 (SVR), M27 (ROR), M28 (ROR), M31 (SVR), M32
        #   (ROR), M33 (SVR)
        data = sample()
        # Expected: IDs ["R6", "R7"]
        # Actual: IDs ["R6", "R7"]
        result = filter_roads(data, min_distance=3.0)
        self.assertEqual([item["id"] for item in result], ["R6", "R7"])
        mutants = {
            name: MUTANTS[name]
            for name in [
                "M1",
                "M2",
                "M3",
                "M4",
                "M5",
                "M8",
                "M9",
                "M16",
                "M17",
                "M18",
                "M19",
                "M21",
                "M23",
                "M25",
                "M26",
                "M27",
                "M28",
                "M31",
                "M32",
                "M33",
            ]
        }
        self.assertEqual(
            survivors(
                mutants, lambda: filter_roads(sample(), min_distance=3.0)
            ),
            [],
        )

    def test_maximum_kept(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Kills: M6 (ROR), M7 (SVR), M24 (ROR), M35 (ROR), M38 (SVR)
        data = sample(roads=[road("R1", "I1", "I2", 2.0)])
        # Expected: IDs ["R1"]
        # Actual: IDs ["R1"]
        result = filter_roads(data, "I1", max_distance=3)
        self.assertEqual([item["id"] for item in result], ["R1"])
        mutants = {
            name: MUTANTS[name] for name in ["M6", "M7", "M24", "M35", "M38"]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: filter_roads(
                    sample(roads=[road("R1", "I1", "I2", 2.0)]),
                    "I1",
                    max_distance=3,
                ),
            ),
            [],
        )

    def test_range_reversed(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Kills: M11 (ROR), M14 (SVR), M15 (SVR)
        data = sample()
        # Expected: ValueError containing "cannot be greater"
        # Actual: ValueError: Minimum distance cannot be greater than maximum
        #   distance.
        with self.assertRaisesRegex(ValueError, "cannot be greater"):
            filter_roads(data, min_distance=5, max_distance=4)
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M11", "M14", "M15"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: filter_roads(sample(), min_distance=5, max_distance=4),
            ),
            [],
        )

    def test_equal_range(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Kills: M10 (ROR), M34 (ROR)
        data = sample()
        # Expected: IDs ["R5"]
        # Actual: IDs ["R5"]
        result = filter_roads(data, min_distance=2.0, max_distance=2.0)
        self.assertEqual([item["id"] for item in result], ["R5"])
        mutants = {name: MUTANTS[name] for name in ["M10", "M34"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: filter_roads(
                    sample(), min_distance=2.0, max_distance=2.0
                ),
            ),
            [],
        )

    def test_minimum_negative(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Kills: M22 (ABS)
        data = sample()
        # Expected: ValueError containing "Minimum distance cannot be negative"
        # Actual: ValueError: Minimum distance cannot be negative.
        with self.assertRaisesRegex(
            ValueError, "Minimum distance cannot be negative"
        ):
            filter_roads(data, min_distance=-0.5)
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M22"]}
        self.assertEqual(
            survivors(
                mutants, lambda: filter_roads(sample(), min_distance=-0.5)
            ),
            [],
        )

    def test_zero_minimum(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Kills: M20 (ROR)
        data = sample(roads=[road("R1")])
        # Expected: IDs ["R1"]
        # Actual: IDs ["R1"]
        result = filter_roads(data, min_distance=0)
        self.assertEqual([item["id"] for item in result], ["R1"])
        mutants = {name: MUTANTS[name] for name in ["M20"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: filter_roads(
                    sample(roads=[road("R1")]), min_distance=0
                ),
            ),
            [],
        )

    def test_minimum_type(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Kills: M4 (ROR), M5 (UOI)
        data = sample()
        # Expected: ValueError containing "Minimum distance must be a number"
        # Actual: ValueError: Minimum distance must be a number.
        with self.assertRaisesRegex(
            ValueError, "Minimum distance must be a number"
        ):
            filter_roads(data, min_distance="a")
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M4", "M5"]}
        self.assertEqual(
            survivors(
                mutants, lambda: filter_roads(sample(), min_distance="a")
            ),
            [],
        )

    def test_no_limits_unknown_place(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Kills: M2 (COR), M4 (ROR), M16 (ROR)
        data = sample()
        # Expected: ValueError containing "X does not exist"
        # Actual: ValueError: Intersection X does not exist.
        with self.assertRaisesRegex(ValueError, "X does not exist"):
            filter_roads(data, "X")
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M2", "M4", "M16"]}
        self.assertEqual(
            survivors(mutants, lambda: filter_roads(sample(), "X")), []
        )

    def test_no_limits_other_place(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Kills: M2 (COR), M3 (COR), M4 (ROR), M23 (ROR), M24 (ROR)
        data = sample(roads=[road("R1", "I1", "I2", 2.0)])
        # Expected: []
        # Actual: []
        result = filter_roads(data, "I3")
        self.assertEqual(result, [])
        mutants = {
            name: MUTANTS[name] for name in ["M2", "M3", "M4", "M23", "M24"]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: filter_roads(
                    sample(roads=[road("R1", "I1", "I2", 2.0)]), "I3"
                ),
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

"""White-box testing, mutation testing.

Function: traffic_app.roads.connect_road
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 11, killed: 11, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 11 / 11 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import sample
from traffic_app.roads import _intersection_exists, connect_road


MUTANTS = {
    "M1": Mutant(
        "UOI",
        connect_road,
        "if not _intersection_exists(data, start):",
        "if _intersection_exists(data, start):",
    ),
    "M2": Mutant(
        "UOI",
        connect_road,
        "if not _intersection_exists(data, end):",
        "if _intersection_exists(data, end):",
    ),
    "M3": Mutant(
        "SVR", connect_road, 'road["start"] = start', 'road["start"] = end'
    ),
    "M4": Mutant(
        "SVR", connect_road, 'road["end"] = end', 'road["end"] = start'
    ),
    "M5": Mutant(
        "ROR", connect_road, "if road is None:", "if road is not None:"
    ),
    "M6": Mutant("ROR", connect_road, "if start == end:", "if start != end:"),
    "M7": Mutant("SVR", connect_road, "if start == end:", "if end == end:"),
    "M8": Mutant(
        "SVR", connect_road, "if start == end:", "if start == start:"
    ),
    "M9": Mutant(
        "SVR",
        connect_road,
        "if not _intersection_exists(data, start):",
        "if not _intersection_exists(data, end):",
    ),
    "M10": Mutant(
        "SVR",
        connect_road,
        "if not _intersection_exists(data, end):",
        "if not _intersection_exists(data, start):",
    ),
    "M11": Mutant(
        "ROR",
        _intersection_exists,
        'item["id"] == intersection_id for item in data.get("intersections", [])',
        'item["id"] != intersection_id for item in data.get("intersections", [])',
    ),
}


class ConnectRoadMutationTest(unittest.TestCase):

    def test_connected(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Kills: M1 (UOI), M2 (UOI), M3 (SVR), M4 (SVR), M5 (ROR), M6 (ROR), M7
        #   (SVR), M8 (SVR)
        data = sample()
        # Expected: result["start"] is "I4"
        # Actual: result["start"] is "I4"
        result = connect_road(data, "R2", "I4", "I5")
        self.assertEqual(result["start"], "I4")
        self.assertEqual(result["end"], "I5")
        mutants = {
            name: MUTANTS[name]
            for name in ["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8"]
        }
        self.assertEqual(
            survivors(
                mutants, lambda: connect_road(sample(), "R2", "I4", "I5")
            ),
            [],
        )

    def test_no_end(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Kills: M9 (SVR), M10 (SVR), M11 (ROR)
        data = sample()
        # Expected: ValueError containing "Intersection Y does not exist"
        # Actual: ValueError: Intersection Y does not exist.
        with self.assertRaisesRegex(
            ValueError, "Intersection Y does not exist"
        ):
            connect_road(data, "R2", "I1", "Y")
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M9", "M10", "M11"]}
        self.assertEqual(
            survivors(
                mutants, lambda: connect_road(sample(), "R2", "I1", "Y")
            ),
            [],
        )

    def test_no_road(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Kills: M5 (ROR)
        data = sample()
        # Expected: ValueError containing "Road R8 does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "Road R8 does not exist"):
            connect_road(data, "R8", "I1", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M5"]}
        self.assertEqual(
            survivors(
                mutants, lambda: connect_road(sample(), "R8", "I1", "I2")
            ),
            [],
        )

    def test_no_start(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Kills: M1 (UOI), M5 (ROR), M9 (SVR), M11 (ROR)
        data = sample()
        # Expected: ValueError containing "Intersection X does not exist"
        # Actual: ValueError: Intersection X does not exist.
        with self.assertRaisesRegex(
            ValueError, "Intersection X does not exist"
        ):
            connect_road(data, "R2", "X", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M1", "M5", "M9", "M11"]}
        self.assertEqual(
            survivors(
                mutants, lambda: connect_road(sample(), "R2", "X", "I2")
            ),
            [],
        )

    def test_same(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Kills: M1 (UOI), M2 (UOI), M5 (ROR), M6 (ROR)
        data = sample()
        # Expected: ValueError containing "two different"
        # Actual: ValueError: A road must connect two different intersections.
        with self.assertRaisesRegex(ValueError, "two different"):
            connect_road(data, "R2", "I4", "I4")
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M5", "M6"]}
        self.assertEqual(
            survivors(
                mutants, lambda: connect_road(sample(), "R2", "I4", "I4")
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

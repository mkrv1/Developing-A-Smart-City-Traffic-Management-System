"""White-box testing, mutation testing.

Function: traffic_app.roads.delete_road
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 5, killed: 5, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 5 / 5 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import incident, record, sample
from traffic_app.roads import delete_road


MUTANTS = {
    "M1": Mutant(
        "UOI",
        delete_road,
        'if any(record["road_id"] == road_id for record in data.get("traffic", [])):',
        'if not any(record["road_id"] == road_id for record in data.get("traffic", [])):',
    ),
    "M2": Mutant(
        "ROR", delete_road, "if road is None:", "if road is not None:"
    ),
    "M3": Mutant(
        "ROR",
        delete_road,
        'if any(record["road_id"] == road_id for record in data.get("traffic", [])):',
        'if any(record["road_id"] != road_id for record in data.get("traffic", [])):',
    ),
    "M4": Mutant(
        "COR",
        delete_road,
        'incident["road_id"] == road_id and incident.get("active")',
        'incident["road_id"] == road_id or incident.get("active")',
    ),
    "M5": Mutant(
        "ROR",
        delete_road,
        'incident["road_id"] == road_id and incident.get("active")',
        'incident["road_id"] != road_id and incident.get("active")',
    ),
}


class DeleteRoadMutationTest(unittest.TestCase):

    def test_unused(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Kills: M1 (UOI), M2 (ROR), M3 (ROR), M4 (COR), M5 (ROR)
        data = sample()
        # Expected: result["id"] is "R7"
        # Actual: result["id"] is "R7"
        result = delete_road(data, "R7")
        self.assertEqual(result["id"], "R7")
        self.assertEqual(len(data["roads"]), 6)
        mutants = {
            name: MUTANTS[name] for name in ["M1", "M2", "M3", "M4", "M5"]
        }
        self.assertEqual(
            survivors(mutants, lambda: delete_road(sample(), "R7")), []
        )

    def test_no_road(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Kills: M2 (ROR)
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            delete_road(data, "R8")
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M2"]}
        self.assertEqual(
            survivors(mutants, lambda: delete_road(sample(), "R8")), []
        )

    def test_traffic(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Kills: M1 (UOI), M2 (ROR), M3 (ROR)
        data = sample(traffic=[record("R7")])
        # Expected: ValueError containing "in use by traffic"
        # Actual: ValueError: Road R7 is in use by traffic records.
        with self.assertRaisesRegex(ValueError, "in use by traffic"):
            delete_road(data, "R7")
        # Nothing was changed.
        self.assertEqual(data, sample(traffic=[record("R7")]))
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M3"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: delete_road(sample(traffic=[record("R7")]), "R7"),
            ),
            [],
        )

    def test_incident(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Kills: M1 (UOI), M2 (ROR), M3 (ROR), M5 (ROR)
        data = sample(incidents=[incident("N1", "R7")])
        # Expected: ValueError containing "active incident"
        # Actual: ValueError: Road R7 has an active incident.
        with self.assertRaisesRegex(ValueError, "active incident"):
            delete_road(data, "R7")
        # Nothing was changed.
        self.assertEqual(data, sample(incidents=[incident("N1", "R7")]))
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M3", "M5"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: delete_road(
                    sample(incidents=[incident("N1", "R7")]), "R7"
                ),
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

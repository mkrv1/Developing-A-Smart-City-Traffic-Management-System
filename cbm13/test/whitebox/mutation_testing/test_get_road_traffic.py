"""White-box testing, mutation testing.

Function: traffic_app.traffic.get_road_traffic
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 11, killed: 11, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 11 / 11 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import record, sample
from traffic_app.traffic import _require_road, get_road_traffic


MUTANTS = {
    "M1": Mutant(
        "ROR",
        get_road_traffic,
        'if record["road_id"] != road_id:',
        'if record["road_id"] == road_id:',
    ),
    "M2": Mutant(
        "COR",
        get_road_traffic,
        "if latest is None or record_time >= latest_time:",
        "if latest is None and record_time >= latest_time:",
    ),
    "M3": Mutant(
        "SVR", get_road_traffic, "latest = record", "latest = latest"
    ),
    "M4": Mutant(
        "SVR",
        get_road_traffic,
        'if record["road_id"] != road_id:',
        'if latest["road_id"] != road_id:',
    ),
    "M5": Mutant(
        "SVR",
        get_road_traffic,
        'record_time = _parse_time(record["updated_at"])',
        'record_time = _parse_time(latest["updated_at"])',
    ),
    "M6": Mutant(
        "ROR",
        get_road_traffic,
        "if latest is None or record_time >= latest_time:",
        "if latest is not None or record_time >= latest_time:",
    ),
    "M7": Mutant(
        "ROR",
        get_road_traffic,
        "if latest is None or record_time >= latest_time:",
        "if latest is None or record_time > latest_time:",
    ),
    "M8": Mutant(
        "ROR",
        get_road_traffic,
        "if latest is None or record_time >= latest_time:",
        "if latest is None or record_time < latest_time:",
    ),
    "M9": Mutant(
        "ABS",
        get_road_traffic,
        "if latest is None or record_time >= latest_time:",
        "if latest is None or abs(record_time) >= latest_time:",
    ),
    "M10": Mutant(
        "ABS",
        get_road_traffic,
        "if latest is None or record_time >= latest_time:",
        "if latest is None or record_time >= abs(latest_time):",
    ),
    "M11": Mutant(
        "ROR",
        _require_road,
        "if find_road(data, road_id) is None:",
        "if find_road(data, road_id) is not None:",
    ),
}


class GetRoadTrafficMutationTest(unittest.TestCase):

    def test_same_time(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Kills: M1 (ROR), M2 (COR), M3 (SVR), M4 (SVR), M5 (SVR), M6 (ROR), M7
        #   (ROR), M8 (ROR), M9 (ABS), M10 (ABS), M11 (ROR)
        data = sample(traffic=[record("R1", "high"), record("R1", "low")])
        # Expected: result["level"] is "low"
        # Actual: result["level"] is "low"
        result = get_road_traffic(data, "R1")
        self.assertEqual(result["level"], "low")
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
                "M11",
            ]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: get_road_traffic(
                    sample(
                        traffic=[record("R1", "high"), record("R1", "low")]
                    ),
                    "R1",
                ),
            ),
            [],
        )

    def test_no_road(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Kills: M11 (ROR)
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            get_road_traffic(data, "R8")
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M11"]}
        self.assertEqual(
            survivors(mutants, lambda: get_road_traffic(sample(), "R8")), []
        )

    def test_other_road(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Kills: M1 (ROR), M4 (SVR), M11 (ROR)
        data = sample(traffic=[record("R2")])
        # Expected: None
        # Actual: None
        result = get_road_traffic(data, "R1")
        self.assertIsNone(result)
        mutants = {name: MUTANTS[name] for name in ["M1", "M4", "M11"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: get_road_traffic(sample(traffic=[record("R2")]), "R1"),
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()

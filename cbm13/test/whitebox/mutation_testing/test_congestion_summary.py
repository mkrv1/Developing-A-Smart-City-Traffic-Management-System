"""White-box testing, mutation testing.

Function: traffic_app.traffic.congestion_summary
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 9, killed: 9, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 9 / 9 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import record, road, sample
from traffic_app.traffic import congestion_summary


MUTANTS = {
    "M1": Mutant("UOI", congestion_summary, "if not roads:", "if roads:"),
    "M2": Mutant(
        "ROR",
        congestion_summary,
        "if latest is None:",
        "if latest is not None:",
    ),
    "M3": Mutant(
        "AOR",
        congestion_summary,
        'summary["no_data"] += 1',
        'summary["no_data"] -= 1',
    ),
    "M4": Mutant(
        "AOR",
        congestion_summary,
        'summary[latest["level"]] += 1',
        'summary[latest["level"]] -= 1',
    ),
    "M5": Mutant(
        "ROR",
        congestion_summary,
        'elif summary["high"] * 2 >= len(roads):',
        'elif summary["high"] * 2 > len(roads):',
    ),
    "M6": Mutant(
        "ROR",
        congestion_summary,
        'elif summary["high"] * 2 >= len(roads):',
        'elif summary["high"] * 2 < len(roads):',
    ),
    "M7": Mutant(
        "AOR",
        congestion_summary,
        'elif summary["high"] * 2 >= len(roads):',
        'elif summary["high"] / 2 >= len(roads):',
    ),
    "M8": Mutant(
        "ROR",
        congestion_summary,
        'elif summary["high"] > 0:',
        'elif summary["high"] >= 0:',
    ),
    "M9": Mutant(
        "ROR",
        congestion_summary,
        'elif summary["high"] > 0:',
        'elif summary["high"] < 0:',
    ),
}


class CongestionSummaryMutationTest(unittest.TestCase):

    def test_exactly_half(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Kills: M1 (UOI), M2 (ROR), M3 (AOR), M4 (AOR), M5 (ROR), M6 (ROR), M7
        #   (AOR)
        data = sample(
            roads=[road("R1"), road("R2")], traffic=[record("R1", "high")]
        )
        # Expected: {"low": 0, "medium": 0, "high": 1, "no_data": 1, "status":
        #   "heavy"}
        # Actual: {"low": 0, "medium": 0, "high": 1, "no_data": 1, "status":
        #   "heavy"}
        result = congestion_summary(data)
        self.assertEqual(
            result,
            {
                "low": 0,
                "medium": 0,
                "high": 1,
                "no_data": 1,
                "status": "heavy",
            },
        )
        mutants = {
            name: MUTANTS[name]
            for name in ["M1", "M2", "M3", "M4", "M5", "M6", "M7"]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: congestion_summary(
                    sample(
                        roads=[road("R1"), road("R2")],
                        traffic=[record("R1", "high")],
                    )
                ),
            ),
            [],
        )

    def test_no_data(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Kills: M8 (ROR)
        data = sample(roads=[road("R1")], traffic=[])
        # Expected: result["no_data"] is 1
        # Actual: result["no_data"] is 1
        result = congestion_summary(data)
        self.assertEqual(result["no_data"], 1)
        self.assertEqual(result["status"], "light")
        mutants = {name: MUTANTS[name] for name in ["M8"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: congestion_summary(
                    sample(roads=[road("R1")], traffic=[])
                ),
            ),
            [],
        )

    def test_one_high_of_three(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Kills: M9 (ROR)
        data = sample(
            roads=[road("R1"), road("R2"), road("R3")],
            traffic=[record("R1", "high")],
        )
        # Expected: result["status"] is "moderate"
        # Actual: result["status"] is "moderate"
        result = congestion_summary(data)
        self.assertEqual(result["status"], "moderate")
        mutants = {name: MUTANTS[name] for name in ["M9"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: congestion_summary(
                    sample(
                        roads=[road("R1"), road("R2"), road("R3")],
                        traffic=[record("R1", "high")],
                    )
                ),
            ),
            [],
        )

    def test_no_roads(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Kills: M1 (UOI)
        data = sample(roads=[])
        # Expected: result["status"] is "no roads"
        # Actual: result["status"] is "no roads"
        result = congestion_summary(data)
        self.assertEqual(result["status"], "no roads")
        mutants = {name: MUTANTS[name] for name in ["M1"]}
        self.assertEqual(
            survivors(mutants, lambda: congestion_summary(sample(roads=[]))),
            [],
        )


if __name__ == "__main__":
    unittest.main()

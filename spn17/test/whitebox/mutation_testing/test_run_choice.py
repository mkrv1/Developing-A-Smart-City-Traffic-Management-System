"""White-box testing, mutation testing.

Function: traffic_app.menu.run_choice
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 13, killed: 13, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 13 / 13 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import incident, road, run_unfinished, sample, with_input
from traffic_app.menu import (
    _add_traffic_update,
    _report_incident,
    _suggest_route,
    run_choice,
)


MUTANTS = {
    "M1": Mutant(
        "ROR", run_choice, "if choice not in OPTIONS:", "if choice in OPTIONS:"
    ),
    "M2": Mutant("ROR", run_choice, "if choice == 5:", "if choice != 5:"),
    "M3": Mutant(
        "UOI", _add_traffic_update, "if not updated_at:", "if updated_at:"
    ),
    "M4": Mutant(
        "SVR",
        _add_traffic_update,
        "record = traffic.record_traffic(data, road_id, level, updated_at)",
        "record = traffic.record_traffic(data, road_id, road_id, updated_at)",
    ),
    "M5": Mutant(
        "SVR",
        _report_incident,
        "data, incident_id, road_id, description, severity",
        "data, incident_id, road_id, description, road_id",
    ),
    "M6": Mutant(
        "SVR",
        _suggest_route,
        "best = routes.best_route(data, start, end)",
        "best = routes.best_route(data, end, end)",
    ),
    "M7": Mutant(
        "SVR",
        _suggest_route,
        "best = routes.best_route(data, start, end)",
        "best = routes.best_route(data, start, start)",
    ),
    "M8": Mutant(
        "ROR", _suggest_route, "if best is None:", "if best is not None:"
    ),
    "M9": Mutant(
        "SVR",
        _suggest_route,
        "other = routes.alternative_route(data, start, end)",
        "other = routes.alternative_route(data, end, end)",
    ),
    "M10": Mutant(
        "SVR",
        _suggest_route,
        "other = routes.alternative_route(data, start, end)",
        "other = routes.alternative_route(data, start, start)",
    ),
    "M11": Mutant(
        "ROR", _suggest_route, "if other is not None:", "if other is None:"
    ),
    "M12": Mutant(
        "SVR",
        _suggest_route,
        'return "No route. " + routes.explain_no_route(data, start, end)',
        'return "No route. " + routes.explain_no_route(data, end, end)',
    ),
    "M13": Mutant(
        "SVR",
        _suggest_route,
        'return "No route. " + routes.explain_no_route(data, start, end)',
        'return "No route. " + routes.explain_no_route(data, start, start)',
    ),
}


class RunChoiceMutationTest(unittest.TestCase):

    def test_two_routes(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Kills: M1 (ROR), M2 (ROR), M6 (SVR), M7 (SVR), M8 (ROR), M9 (SVR),
        #   M10 (SVR), M11 (ROR)
        data = sample(
            roads=[road("R1"), road("R2", distance=2.0)],
            traffic=[],
            incidents=[],
        )
        # Expected: "Best route: R1 (score 1.0). Alternative: R2 (score 2.0)."
        # Actual: "Best route: R1 (score 1.0). Alternative: R2 (score 2.0)."
        result = with_input(["I1", "I2"], run_choice, data, 4)
        self.assertEqual(
            result, "Best route: R1 (score 1.0). Alternative: R2 (score 2.0)."
        )
        mutants = {
            name: MUTANTS[name]
            for name in ["M1", "M2", "M6", "M7", "M8", "M9", "M10", "M11"]
        }
        self.assertEqual(
            survivors(
                mutants,
                lambda: with_input(
                    ["I1", "I2"],
                    run_choice,
                    sample(
                        roads=[road("R1"), road("R2", distance=2.0)],
                        traffic=[],
                        incidents=[],
                    ),
                    4,
                ),
            ),
            [],
        )

    def test_traffic_time(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Kills: M3 (UOI), M4 (SVR)
        data = sample()
        # Expected: "Recorded medium traffic on R7 at 2026-12-31T11:00:00."
        # Actual: "Recorded medium traffic on R7 at 2026-12-31T11:00:00."
        result = with_input(
            ["R7", "medium", "2026-12-31T11:00:00"], run_choice, data, 1
        )
        self.assertEqual(
            result, "Recorded medium traffic on R7 at 2026-12-31T11:00:00."
        )
        mutants = {name: MUTANTS[name] for name in ["M3", "M4"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: with_input(
                    ["R7", "medium", "2026-12-31T11:00:00"],
                    run_choice,
                    sample(),
                    1,
                ),
            ),
            [],
        )

    def test_no_route(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Kills: M12 (SVR), M13 (SVR)
        data = sample(
            roads=[road("R1")], incidents=[incident("N1", severity="high")]
        )
        # Expected: "No route. All routes are blocked by incidents."
        # Actual: "No route. All routes are blocked by incidents."
        result = with_input(["I1", "I2"], run_choice, data, 4)
        self.assertEqual(
            result, "No route. All routes are blocked by incidents."
        )
        mutants = {name: MUTANTS[name] for name in ["M12", "M13"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: with_input(
                    ["I1", "I2"],
                    run_choice,
                    sample(
                        roads=[road("R1")],
                        incidents=[incident("N1", severity="high")],
                    ),
                    4,
                ),
            ),
            [],
        )

    def test_incident(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Kills: M5 (SVR)
        data = sample()
        # Expected: "Reported incident N6 on R7. Priority: low."
        # Actual: "Reported incident N6 on R7. Priority: low."
        result = with_input(
            ["N6", "R7", "Fallen tree", "low"], run_choice, data, 2
        )
        self.assertEqual(result, "Reported incident N6 on R7. Priority: low.")
        mutants = {name: MUTANTS[name] for name in ["M5"]}
        self.assertEqual(
            survivors(
                mutants,
                lambda: with_input(
                    ["N6", "R7", "Fallen tree", "low"], run_choice, sample(), 2
                ),
            ),
            [],
        )

    def test_summary(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Kills: M1 (ROR), M2 (ROR)
        data = sample(roads=[])
        # Expected: "City traffic: no roads. Low 0, medium 0, high 0, no data
        #   0."
        # Actual: "City traffic: no roads. Low 0, medium 0, high 0, no data 0."
        result = run_choice(data, 3)
        self.assertEqual(
            result,
            "City traffic: no roads. Low 0, medium 0, high 0, no data 0.",
        )
        mutants = {name: MUTANTS[name] for name in ["M1", "M2"]}
        self.assertEqual(
            survivors(mutants, lambda: run_choice(sample(roads=[]), 3)), []
        )

    def test_not_an_option(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Kills: M1 (ROR)
        data = sample()
        # Expected: ValueError containing "0 is not an option"
        # Actual: ValueError: 0 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "0 is not an option"):
            run_choice(data, 0)
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M1"]}
        self.assertEqual(
            survivors(mutants, lambda: run_choice(sample(), 0)), []
        )

    def test_exit(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Kills: M1 (ROR), M2 (ROR)
        data = sample()
        # Expected: "Goodbye."
        # Actual: "Goodbye."
        result = run_choice(data, 5)
        self.assertEqual(result, "Goodbye.")
        mutants = {name: MUTANTS[name] for name in ["M1", "M2"]}
        self.assertEqual(
            survivors(mutants, lambda: run_choice(sample(), 5)), []
        )

    def test_unfinished(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Kills: M1 (ROR), M2 (ROR)
        data = sample()
        # Expected: "Suggest a route is not available yet."
        # Actual: "Suggest a route is not available yet."
        result = run_unfinished(data, 4)
        self.assertEqual(result, "Suggest a route is not available yet.")
        mutants = {name: MUTANTS[name] for name in ["M1", "M2"]}
        self.assertEqual(
            survivors(mutants, lambda: run_unfinished(sample(), 4)), []
        )


if __name__ == "__main__":
    unittest.main()

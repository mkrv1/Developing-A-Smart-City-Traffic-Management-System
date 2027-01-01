"""Run every member's tests one technique at a time and show the coverage.

    python run_tests.py              all members
    python run_tests.py cbm13        one member

Install the tools first: python -m pip install -r requirements.txt
Without them the tests still run, but there is no coverage, the tests that
call z3 are skipped and the Pynguin files are not run.
"""

import glob
import importlib.util
import os
import subprocess
import sys
import unittest

try:
    import coverage
except ImportError:
    coverage = None

ROOT = os.path.dirname(os.path.abspath(__file__))
TECHNIQUES = (
    "blackbox/equivalence_partitioning",
    "blackbox/boundary_value_analysis",
    "blackbox/category_partition",
    "blackbox/random_testing",
    "whitebox/statement_testing",
    "whitebox/branch_testing",
    "whitebox/condition_testing",
    "whitebox/loop_testing",
    "whitebox/mutation_testing",
    "whitebox/symbolic_execution",
    "whitebox/concolic_testing",
)
# Each member's coverage is measured on the files that member owns.
MEMBERS = {
    "mkrv1": ["traffic_app/roads.py", "traffic_app/storage.py"],
    "cbm13": ["traffic_app/traffic.py"],
    "mg600": ["traffic_app/incidents.py"],
    "spn17": ["traffic_app/routes.py", "traffic_app/menu.py", "main.py"],
}


def run_technique(member, technique):
    """Run one test package. Return (result, coverage percentage or None)."""
    cover = None
    if coverage is not None:
        files = [os.path.join(ROOT, name) for name in MEMBERS[member]]
        cover = coverage.Coverage(branch=True, include=files, data_file=None)
        cover.start()
    # Import the application again so that its import-time lines are counted.
    for name in list(sys.modules):
        if name.split(".")[0] in (
            "traffic_app",
            "main",
            "testing_helpers",
            "symbolic_tools",
            "mutation_tools",
            *MEMBERS,
        ):
            del sys.modules[name]
    folder = os.path.join(ROOT, member, "test", *technique.split("/"))
    suite = unittest.TestLoader().discover(folder, top_level_dir=ROOT)
    with open(os.devnull, "w", encoding="utf-8") as nowhere:
        result = unittest.TextTestRunner(verbosity=0, stream=nowhere).run(
            suite
        )
        if cover is None:
            return result, None
        cover.stop()
        return result, cover.report(file=nowhere)


def run_pynguin(member):
    """Run the member's Pynguin files with pytest. Return True if they pass."""
    folder = os.path.join(ROOT, member, "test")
    files = glob.glob(
        os.path.join(folder, "**", "*_pynguin_test.py"), recursive=True
    )
    command = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"]
    done = subprocess.run(
        command + sorted(files), cwd=ROOT, capture_output=True, text=True
    )
    lines = done.stdout.strip().splitlines() or ["pytest did not start"]
    print(f"{member:8}{'Pynguin files (pytest)':38}{lines[-1]}")
    if done.returncode != 0:
        print(done.stdout + done.stderr)
    return done.returncode == 0


def main():
    """Run the chosen members' tests and return the exit code."""
    chosen = sys.argv[1:] or list(MEMBERS)
    unknown = [member for member in chosen if member not in MEMBERS]
    if unknown:
        print(f"Unknown member: {', '.join(unknown)}.")
        print(f"Choose from: {', '.join(MEMBERS)}.")
        return 2
    all_passed = True
    print(
        f"{'Member':8}{'Technique':38}"
        f"{'Tests':>6}{'Passed':>8}{'Skipped':>9}{'Coverage':>10}"
    )
    for member in chosen:
        percents = []
        for technique in TECHNIQUES:
            result, percent = run_technique(member, technique)
            # One test can fail many times (random runs): keep the first.
            problems = {}
            for test, details in result.failures + result.errors:
                problems.setdefault(test.id().split(" ")[0], details)
            skipped = len(result.skipped)
            passed = result.testsRun - len(problems) - skipped
            shown = "-"
            if percent is not None:
                shown = f"{percent:.0f}%"
                percents.append(percent)
            print(
                f"{member:8}{technique:38}"
                f"{result.testsRun:>6}{passed:>8}{skipped:>9}{shown:>10}"
            )
            for test, details in problems.items():
                all_passed = False
                print(f"\nFAILED: {test}\n{details}")
        if percents:
            average = sum(percents) / len(percents)
            print(f"{member:8}{'average coverage':38}{average:>32.0f}%")
        if importlib.util.find_spec("pytest") is not None:
            all_passed = run_pynguin(member) and all_passed
    print("All tests passed." if all_passed else "Some tests failed.")
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())

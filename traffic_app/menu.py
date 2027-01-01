"""Text menu (member D: spn17).

The menu is the only place that asks for input and loads or saves the data
file.
"""

import os
from datetime import datetime

from traffic_app import incidents, routes, storage, traffic

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "traffic_data.json")  # working copy
SAMPLE_PATH = os.path.join(
    BASE_DIR, "data", "sample_data.json"
)  # first run only

OPTIONS = {
    1: "Add a traffic update",
    2: "Report an incident",
    3: "View congestion summary",
    4: "Suggest a route",
    5: "Exit",
}


def _ask(prompt: str) -> str:
    """Ask the operator for one value and return it trimmed."""
    return input(prompt).strip()


def _add_traffic_update(data: dict) -> str:
    road_id = _ask("Road ID (e.g. R1): ")
    level = _ask("Level (low/medium/high): ")
    updated_at = _ask("Time (e.g. 2026-12-31T09:00:00, blank for now): ")
    if not updated_at:
        updated_at = datetime.now().isoformat(timespec="seconds")
    record = traffic.record_traffic(data, road_id, level, updated_at)
    return f"Recorded {record['level']} traffic on {road_id} at {updated_at}."


def _report_incident(data: dict) -> str:
    incident_id = _ask("New incident ID (e.g. N5): ")
    road_id = _ask("Road ID (e.g. R1): ")
    description = _ask("Description (5-200 characters): ")
    severity = _ask("Severity (low/medium/high): ").lower()
    incidents.report_incident(
        data, incident_id, road_id, description, severity
    )
    priority = incidents.incident_priority(data, incident_id)
    return (
        f"Reported incident {incident_id} on {road_id}. Priority: {priority}."
    )


def _view_congestion(data: dict) -> str:
    summary = traffic.congestion_summary(data)
    return (
        f"City traffic: {summary['status']}. "
        f"Low {summary['low']}, medium {summary['medium']}, "
        f"high {summary['high']}, no data {summary['no_data']}."
    )


def _suggest_route(data: dict) -> str:
    start = _ask("Start intersection (e.g. I1): ")
    end = _ask("End intersection (e.g. I4): ")
    best = routes.best_route(data, start, end)
    if best is None:
        return "No route. " + routes.explain_no_route(data, start, end)
    message = (
        f"Best route: {' > '.join(best['roads'])} (score {best['score']})."
    )
    other = routes.alternative_route(data, start, end)
    if other is not None:
        message += (
            f" Alternative: {' > '.join(other['roads'])} "
            f"(score {other['score']})."
        )
    return message


ACTIONS = {
    1: _add_traffic_update,
    2: _report_incident,
    3: _view_congestion,
    4: _suggest_route,
}


def read_choice(text: str) -> int:
    """Return the option number the operator typed.

    Raises ValueError if text is empty, not a whole number, or not in OPTIONS.
    """
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("Please type a number from 1 to 5.")
    try:
        choice = int(cleaned)
    except ValueError as error:
        raise ValueError(
            f"'{cleaned}' is not a whole number. Type 1 to 5."
        ) from error
    if choice not in OPTIONS:
        raise ValueError(f"{choice} is not an option. Type 1 to 5.")
    return choice


def run_choice(data, choice):
    """Connect menu options to features.               Story #11, Sprint 1

    Asks for the inputs each option needs (input()), calls the feature and
    returns a message string to print.
        1 -> traffic.record_traffic          2 -> incidents.report_incident
        3 -> traffic.congestion_summary      4 -> routes.best_route
        5 -> return "Goodbye."
    If a feature still raises NotImplementedError, return
    "<option> is not available yet." instead of crashing.
    Errors (ValueError): choice not in OPTIONS. Let feature ValueErrors
    pass up to show_menu.
    Tip for testing: keep the input() calls in small helpers so tests can
    replace them.
    """
    raise NotImplementedError("run_choice")


def show_menu():
    """Create the text menu.                           Story #10, Sprint 1

    1. Load data with storage.load_data (DATA_PATH, or SAMPLE_PATH if
       DATA_PATH does not exist yet).
    2. Loop: print OPTIONS, read a choice with input() and read_choice,
       run it with run_choice, print the message, save with
       storage.save_data(DATA_PATH, data).
    3. On ValueError, print the message and show the menu again.
    4. Stop after option 5.
    """
    raise NotImplementedError("show_menu")

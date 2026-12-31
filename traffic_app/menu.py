"""Text menu (member D: spn17).

STARTER FILE: the function bodies are yours to write.
The menu is the only place that loads and saves the data file.

Useful:
    from traffic_app import storage, traffic, incidents, routes
    DATA_PATH = "data/traffic_data.json"     # working copy
    SAMPLE_PATH = "data/sample_data.json"    # used if DATA_PATH is missing
"""

OPTIONS = {
    1: "Add a traffic update",
    2: "Report an incident",
    3: "View congestion summary",
    4: "Suggest a route",
    5: "Exit",
}


def read_choice(text):
    """Handle invalid menu input.                      Story #12, Sprint 1

    Input:  the raw text the operator typed.
    Output: the option number as an int (1-5).
    Errors (ValueError, with a message telling the operator what to type):
        - text is empty or only spaces
        - text is not a whole number ("abc", "2.5")
        - the number is not in OPTIONS
    """
    raise NotImplementedError("read_choice")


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

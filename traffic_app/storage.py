"""Shared JSON text-file storage.

Every feature works on one ``data`` dict with four lists:
``intersections``, ``roads``, ``traffic`` and ``incidents``.
Only the menu calls these functions; feature functions never touch files.
"""

import json
import os

LIST_KEYS = ("intersections", "roads", "traffic", "incidents")


def empty_data() -> dict:
    """Return a new, empty data structure with all four lists."""
    return {key: [] for key in LIST_KEYS}


def _check_path(path: str) -> None:
    if not isinstance(path, str) or not path.strip():
        raise ValueError("A file path is required.")


def load_data(path: str) -> dict:
    """Load all records from a JSON file.

    Returns the empty structure if the file does not exist yet.
    Raises ValueError if the file is not valid JSON, is not a JSON object,
    or holds one of the four keys with a value that is not a list.
    Missing keys are added as empty lists.
    """
    _check_path(path)
    if not os.path.exists(path):
        return empty_data()
    try:
        with open(path, encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError(f"{path} is not valid JSON: {error}") from error
    if not isinstance(data, dict):
        raise ValueError(f"{path} must contain a JSON object.")
    for key in LIST_KEYS:
        value = data.setdefault(key, [])
        if not isinstance(value, list):
            raise ValueError(f"'{key}' in {path} must be a list.")
    return data


def save_data(path: str, data: dict) -> None:
    """Save all records to a JSON file, creating its folder if needed.

    Raises ValueError if ``data`` is not a dict or is missing one of the
    four lists.
    """
    _check_path(path)
    if not isinstance(data, dict):
        raise ValueError("Data must be a dictionary.")
    for key in LIST_KEYS:
        if not isinstance(data.get(key), list):
            raise ValueError(f"Data is missing the '{key}' list.")
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)

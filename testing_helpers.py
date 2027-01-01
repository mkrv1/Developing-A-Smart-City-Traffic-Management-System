"""Helpers shared by every member's tests. Not part of the application."""

import contextlib
import copy
import io
import json
import os
import sys
import tempfile
from unittest import mock

import main as main_module
from traffic_app import menu, storage

ROOT = os.path.dirname(os.path.abspath(__file__))
with open(
    os.path.join(ROOT, "data", "sample_data.json"), encoding="utf-8"
) as _file:
    _SAMPLE = json.load(_file)

LEVELS = ["low", "medium", "high"]


# ---------- test data ----------


def sample(**overrides):
    """Return a fresh copy of the sample data, with any lists replaced."""
    data = copy.deepcopy(_SAMPLE)
    data.update(copy.deepcopy(overrides))
    return data


def road(road_id, start="I1", end="I2", distance=1.0):
    """Return a road record."""
    return {
        "id": road_id,
        "name": f"Road {road_id}",
        "start": start,
        "end": end,
        "distance": distance,
    }


def record(road_id, level="low", time="09:00"):
    """Return a traffic record on 31 December 2026 at the given HH:MM."""
    return {
        "road_id": road_id,
        "level": level,
        "updated_at": f"2026-12-31T{time}:00",
    }


def incident(incident_id, road_id="R1", severity="low", active=True):
    """Return an incident record."""
    return {
        "id": incident_id,
        "road_id": road_id,
        "description": "Test incident",
        "severity": severity,
        "active": active,
    }


def random_city(rng):
    """Return a random, valid data dict. The same rng seed gives the same city."""
    places = [f"I{n}" for n in range(1, rng.randint(2, 5) + 1)]
    roads = []
    for number in range(1, rng.randint(0, 7) + 1):
        start, end = rng.sample(places, 2)
        roads.append(
            road(f"R{number}", start, end, round(rng.uniform(0.1, 20), 1))
        )
    traffic, incidents = [], []
    if roads:
        for _ in range(rng.randint(0, 8)):
            time = f"{rng.randint(0, 23):02d}:{rng.randint(0, 59):02d}"
            traffic.append(
                record(rng.choice(roads)["id"], rng.choice(LEVELS), time)
            )
        for number in range(1, rng.randint(0, 6) + 1):
            incidents.append(
                incident(
                    f"N{number}",
                    rng.choice(roads)["id"],
                    rng.choice(LEVELS),
                    rng.random() < 0.6,
                )
            )
    rng.shuffle(roads)
    rng.shuffle(incidents)
    return {
        "intersections": [
            {"id": place, "name": f"Place {place}"} for place in places
        ],
        "roads": roads,
        "traffic": traffic,
        "incidents": incidents,
    }


# ---------- running code that uses input() or files ----------


def with_input(answers, function, *args):
    """Call function(*args) while input() returns the answers in order."""
    with mock.patch("builtins.input", side_effect=list(answers)):
        return function(*args)


def run_unfinished(data, choice):
    """Call menu.run_choice while that option's feature is not implemented."""

    def unfinished(_data):
        raise NotImplementedError

    with mock.patch.dict(menu.ACTIONS, {choice: unfinished}):
        return menu.run_choice(data, choice)


def menu_session(answers, saved=None, start=menu.show_menu):
    """Run the menu with typed answers and a temporary working data file.

    saved is the text already in the working file, or None for a first run.
    Returns {"output": printed text, "saved": data in the file afterwards}.
    """
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "traffic_data.json")
        if saved is not None:
            with open(path, "w", encoding="utf-8") as file:
                file.write(saved)
        output = io.StringIO()
        with mock.patch.object(
            menu, "DATA_PATH", path
        ), contextlib.redirect_stdout(output):
            with_input(answers, start)
        written = None
        if os.path.exists(path):
            with open(path, encoding="utf-8") as file:
                written = file.read()
        try:
            written = json.loads(written) if written else None
        except json.JSONDecodeError:
            pass
        return {"output": output.getvalue(), "saved": written}


def main_session(answers, saved=None):
    """Run main.main() like menu_session."""
    return menu_session(answers, saved, start=main_module.main)


def load_text(text):
    """Write text to a temporary file and load it with storage.load_data."""
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "data.json")
        with open(path, "w", encoding="utf-8") as file:
            file.write(text)
        return storage.load_data(path)


def save_and_read(data, path="data.json"):
    """Save data to a path inside a temporary folder and return the file's JSON."""
    old_folder = os.getcwd()
    with tempfile.TemporaryDirectory() as folder:
        os.chdir(folder)
        try:
            storage.save_data(path, data)
            with open(path, encoding="utf-8") as file:
                return json.load(file)
        finally:
            os.chdir(old_folder)


# ---------- concolic testing ----------


def trace_path(function, call):
    """Run call() and return the path it took through function's module.

    The path is the ordered tuple of executed line numbers: the concrete
    half of concolic testing. Errors are part of the path, so ValueError is
    swallowed here (the individual tests check it).
    """
    filename = function.__code__.co_filename
    lines = []

    def tracer(frame, event, _arg):
        if frame.f_code.co_filename != filename:
            return None
        if event == "line":
            lines.append(frame.f_lineno)
        return tracer

    old_tracer = sys.gettrace()
    sys.settrace(tracer)
    try:
        call()
    except ValueError:
        pass
    finally:
        sys.settrace(old_tracer)
    return tuple(lines)

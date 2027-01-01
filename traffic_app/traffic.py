"""Traffic updates and congestion (member B: cbm13).

All functions work on the shared ``data`` dict described in
docs/data-formats.md and raise ValueError with a clear message on bad input.
"""

from datetime import datetime
from typing import Optional

from traffic_app.roads import find_road, list_roads

LEVELS = ("low", "medium", "high")
LEVEL_SCORES = {"low": 1, "medium": 2, "high": 3}
MAX_CONGESTION_SCORE = 5


def _parse_time(text: str) -> datetime:
    """Return ISO text as a datetime, or raise ValueError.

    Times with a time zone are rejected: they cannot be compared with the
    plain local times used everywhere else in the data.
    """
    try:
        moment = datetime.fromisoformat(text)
    except (TypeError, ValueError) as error:
        raise ValueError(
            "Time must be ISO text such as 2026-12-31T09:00:00."
        ) from error
    if moment.tzinfo is not None:
        raise ValueError("Time must not include a time zone.")
    return moment


def _require_road(data: dict, road_id: str) -> None:
    """Raise ValueError if the road does not exist."""
    if find_road(data, road_id) is None:
        raise ValueError(f"Road {road_id} does not exist.")


def validate_level(level: str) -> str:
    """Return a traffic level trimmed and in lowercase.

    Raises ValueError if level is None, not text, empty, or not one of LEVELS.
    """
    if level is None:
        raise ValueError("Traffic level is required.")
    if not isinstance(level, str):
        raise ValueError("Traffic level must be text.")
    cleaned = level.strip().lower()
    if not cleaned:
        raise ValueError("Traffic level cannot be empty.")
    if cleaned not in LEVELS:
        raise ValueError("Traffic level must be low, medium or high.")
    return cleaned


def record_traffic(data, road_id, level, updated_at):
    """Record a traffic update.                        Story #4, Sprint 1

    Appends {"road_id", "level", "updated_at"} to data["traffic"] and
    returns it. Store the level as returned by validate_level.
    Errors (ValueError):
        - the road does not exist (use find_road)
        - the level is invalid (use validate_level)
        - updated_at is not valid ISO text (datetime.fromisoformat fails)
    Example: record_traffic(data, "R2", "High", "2026-12-31T10:00:00")
    """
    raise NotImplementedError("record_traffic")


def get_road_traffic(data, road_id):
    """View traffic for one road.                      Story #6, Sprint 1

    Output: the road's LATEST traffic record (largest updated_at),
            or None if the road has no records.
    Errors (ValueError): the road does not exist.
    Sample data: R1 has two records; the latest is "medium" at 09:30.
    """
    raise NotImplementedError("get_road_traffic")


def update_traffic(data, road_id, level, updated_at):
    """Update a road's traffic.                        Story #16, Sprint 2

    Replaces the road's latest record with the new level and time, and
    returns the updated record.
    Errors (ValueError):
        - the road does not exist
        - the road has no record yet (message: use record_traffic first)
        - the level or time is invalid
        - updated_at is older than the current latest record
    """
    raise NotImplementedError("update_traffic")


def congestion_summary(data):
    """Show a congestion summary.                      Story #17, Sprint 2

    Uses each road's latest level. Output:
        {"low": n, "medium": n, "high": n, "no_data": n, "status": s}
    status:
        - "no roads"  if there are no roads
        - "heavy"     if at least half of all roads are high
        - "moderate"  if any road is high
        - "light"     otherwise
    """
    raise NotImplementedError("congestion_summary")


def find_roads_without_traffic(data):
    """Handle roads with no traffic update.            Story #18, Sprint 2

    Output: sorted list of road IDs that have no traffic record.
    Sample data: ["R6", "R7"].
    """
    raise NotImplementedError("find_roads_without_traffic")


def apply_incident_effects(data, road_id):
    """Add incident effects to congestion.             Story #28, Sprint 3

    base  = latest level score: low 1, medium 2, high 3, no data 0
    extra = 1 for each ACTIVE incident on this road (read data["incidents"])
    score = base + extra, but never more than 5
    Output: {"road_id": ..., "base": ..., "extra": ..., "score": ...}
    Errors (ValueError): the road does not exist.
    """
    raise NotImplementedError("apply_incident_effects")


def rank_congested_roads(data, limit=None):
    """Rank the most congested roads.                  Story #29, Sprint 3

    Output: list of apply_incident_effects results, highest score first;
            equal scores sorted by road ID. limit=None returns all roads,
            otherwise only the first `limit`.
    Errors (ValueError): limit is not a whole number (bool counts as not),
                         or limit is 0 or less.
    """
    raise NotImplementedError("rank_congested_roads")


def flag_outdated_traffic(data, now, max_age_minutes):
    """Flag outdated traffic data.                     Story #30, Sprint 3

    Output: sorted list of road IDs whose LATEST update is more than
            max_age_minutes older than `now`. Roads with no data are not
            included (find_roads_without_traffic covers those).
    Errors (ValueError): now is not valid ISO text; max_age_minutes is not
                         a number or is 0 or less.
    """
    raise NotImplementedError("flag_outdated_traffic")

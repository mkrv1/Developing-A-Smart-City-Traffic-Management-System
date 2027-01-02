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


def record_traffic(
    data: dict, road_id: str, level: str, updated_at: str
) -> dict:
    """Add a traffic record for a road and return it.

    Raises ValueError if the road does not exist, or the level or time is
    invalid.
    """
    _require_road(data, road_id)
    level = validate_level(level)
    _parse_time(updated_at)
    record = {"road_id": road_id, "level": level, "updated_at": updated_at}
    data.setdefault("traffic", []).append(record)
    return record


def get_road_traffic(data: dict, road_id: str) -> Optional[dict]:
    """Return a road's latest traffic record, or None if it has none.

    If two records have the same time, the one recorded last is returned.
    Raises ValueError if the road does not exist.
    """
    _require_road(data, road_id)
    latest = None
    latest_time = None
    for record in data.get("traffic", []):
        if record["road_id"] != road_id:
            continue
        record_time = _parse_time(record["updated_at"])
        if latest is None or record_time >= latest_time:
            latest = record
            latest_time = record_time
    return latest


def update_traffic(
    data: dict, road_id: str, level: str, updated_at: str
) -> dict:
    """Replace the level and time of a road's latest record and return it.

    Raises ValueError if the road does not exist or has no record yet, the
    level or time is invalid, or the time is older than the latest record.
    A failed update changes nothing.
    """
    latest = get_road_traffic(data, road_id)
    if latest is None:
        raise ValueError(
            f"Road {road_id} has no traffic record. Use record_traffic first."
        )
    level = validate_level(level)
    if _parse_time(updated_at) < _parse_time(latest["updated_at"]):
        raise ValueError("The new time is older than the latest record.")
    latest["level"] = level
    latest["updated_at"] = updated_at
    return latest


def congestion_summary(data: dict) -> dict:
    """Count roads by latest traffic level and give an overall status.

    Status is "no roads", "heavy" (at least half of all roads are high),
    "moderate" (any road is high) or "light".
    """
    summary = {"low": 0, "medium": 0, "high": 0, "no_data": 0}
    roads = list_roads(data)
    for road in roads:
        latest = get_road_traffic(data, road["id"])
        if latest is None:
            summary["no_data"] += 1
        else:
            summary[latest["level"]] += 1
    if not roads:
        summary["status"] = "no roads"
    elif summary["high"] * 2 >= len(roads):
        summary["status"] = "heavy"
    elif summary["high"] > 0:
        summary["status"] = "moderate"
    else:
        summary["status"] = "light"
    return summary


def find_roads_without_traffic(data: dict) -> list:
    """Return the sorted IDs of roads that have no traffic record."""
    result = []
    for road in list_roads(data):
        if get_road_traffic(data, road["id"]) is None:
            result.append(road["id"])
    return result


def apply_incident_effects(data: dict, road_id: str) -> dict:
    """Return a road's congestion score including its active incidents.

    base is the latest level score (0 with no data), extra is 1 per active
    incident, and score is their sum capped at MAX_CONGESTION_SCORE.
    Raises ValueError if the road does not exist.
    """
    latest = get_road_traffic(data, road_id)
    if latest is None:
        base = 0
    else:
        base = LEVEL_SCORES[latest["level"]]
    extra = 0
    for incident in data.get("incidents", []):
        if incident["road_id"] == road_id and incident["active"]:
            extra += 1
    score = min(base + extra, MAX_CONGESTION_SCORE)
    return {"road_id": road_id, "base": base, "extra": extra, "score": score}


def rank_congested_roads(data: dict, limit: Optional[int] = None) -> list:
    """Return apply_incident_effects results, most congested road first.

    Equal scores are sorted by road ID. limit keeps only the first results.
    Raises ValueError if limit is not a whole number greater than 0.
    """
    if limit is not None:
        if not isinstance(limit, int) or isinstance(limit, bool):
            raise ValueError("Limit must be a whole number.")
        if limit <= 0:
            raise ValueError("Limit must be greater than 0.")
    results = [
        apply_incident_effects(data, road["id"]) for road in list_roads(data)
    ]
    results.sort(key=lambda result: (-result["score"], result["road_id"]))
    return results[:limit]


def flag_outdated_traffic(
    data: dict, now: str, max_age_minutes: float
) -> list:
    """Return sorted IDs of roads whose latest record is too old.

    Too old means more than max_age_minutes before now. Roads with no data
    are not included. Raises ValueError if now is not valid ISO text or
    max_age_minutes is not a number greater than 0.
    """
    current_time = _parse_time(now)
    if not isinstance(max_age_minutes, (int, float)) or isinstance(
        max_age_minutes, bool
    ):
        raise ValueError("Maximum age must be a number.")
    if not max_age_minutes > 0:
        raise ValueError("Maximum age must be greater than 0.")
    result = []
    for road in list_roads(data):
        latest = get_road_traffic(data, road["id"])
        if latest is None:
            continue
        age = current_time - _parse_time(latest["updated_at"])
        if age.total_seconds() / 60 > max_age_minutes:
            result.append(road["id"])
    return result

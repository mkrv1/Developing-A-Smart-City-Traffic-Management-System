"""Roads and intersections (member A: mkrv1).

All functions work on the shared ``data`` dict described in
docs/data-formats.md and raise ValueError with a clear message on bad input.
"""

from typing import Optional

MAX_DISTANCE_KM = 100

ROAD_FIELDS = ("id", "name", "start", "end", "distance")
UPDATABLE_FIELDS = ("name", "start", "end", "distance")


def _is_text(value: object) -> bool:
    """Return True if value is a non-empty string."""
    return isinstance(value, str) and value.strip() != ""


def _is_number(value: object) -> bool:
    """Return True if value is an int or float (bool is not a number here)."""
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _intersection_exists(data: dict, intersection_id: str) -> bool:
    """Return True if an intersection with this ID is in data."""
    return any(
        item["id"] == intersection_id for item in data.get("intersections", [])
    )


def add_road(
    data: dict, road_id: str, name: str, start: str, end: str, distance: float
) -> dict:
    """Add a road and return it.

    Raises ValueError if the road fails validate_road.
    """
    road = {
        "id": road_id,
        "name": name,
        "start": start,
        "end": end,
        "distance": distance,
    }
    validate_road(data, road)
    data.setdefault("roads", []).append(road)
    return road


def list_roads(data: dict) -> list:
    """Return all roads sorted by ID, or an empty list if there are none."""
    return sorted(data.get("roads", []), key=lambda road: road["id"])


def find_road(data: dict, road_id: str) -> Optional[dict]:
    """Return the road with this ID, or None if there is no such road.

    Raises ValueError if road_id is not non-empty text.
    """
    if not _is_text(road_id):
        raise ValueError("Road ID must be non-empty text.")
    for road in data.get("roads", []):
        if road["id"] == road_id:
            return road
    return None


def add_intersection(data: dict, intersection_id: str, name: str) -> dict:
    """Add an intersection and return it.

    Raises ValueError if the ID or name is empty, or the ID already exists.
    """
    if not _is_text(intersection_id):
        raise ValueError("Intersection ID must be non-empty text.")
    if not _is_text(name):
        raise ValueError("Intersection name must be non-empty text.")
    if _intersection_exists(data, intersection_id):
        raise ValueError(f"Intersection {intersection_id} already exists.")
    intersection = {"id": intersection_id, "name": name}
    data.setdefault("intersections", []).append(intersection)
    return intersection


def connect_road(data: dict, road_id: str, start: str, end: str) -> dict:
    """Connect an existing road to two different, existing intersections.

    Returns the updated road. Raises ValueError if the road or either
    intersection does not exist, or if start and end are the same.
    """
    road = find_road(data, road_id)
    if road is None:
        raise ValueError(f"Road {road_id} does not exist.")
    if not _intersection_exists(data, start):
        raise ValueError(f"Intersection {start} does not exist.")
    if not _intersection_exists(data, end):
        raise ValueError(f"Intersection {end} does not exist.")
    if start == end:
        raise ValueError("A road must connect two different intersections.")
    road["start"] = start
    road["end"] = end
    return road


def validate_road(data, road):
    """Reject duplicate or invalid road data.          Story #15, Sprint 2

    Output: True if valid.
    Errors (ValueError):
        - road is not a dict, or a field in ROAD_FIELDS is missing
        - id or name is empty
        - distance is not a number or not in (0, 100]
        - start equals end, or either intersection does not exist
        - another road already has this id
    """
    raise NotImplementedError("validate_road")


def update_road(data: dict, road_id: str, changes: dict) -> dict:
    """Update a road's name, start, end or distance and return the road.

    The changed road is validated before anything is changed, so a failed
    update leaves the road as it was. Raises ValueError if the road does not
    exist, changes is empty or not a dict, it tries to change the ID, it has
    an unknown field, or the result is not a valid road.
    """
    road = find_road(data, road_id)
    if road is None:
        raise ValueError(f"Road {road_id} does not exist.")
    if not isinstance(changes, dict) or not changes:
        raise ValueError("Changes must be a non-empty dictionary.")
    if "id" in changes:
        raise ValueError("A road's ID cannot be changed.")
    unknown = [field for field in changes if field not in UPDATABLE_FIELDS]
    if unknown:
        raise ValueError("Unknown road field: " + ", ".join(unknown) + ".")
    updated = dict(road)
    updated.update(changes)
    other_roads = [
        other for other in data.get("roads", []) if other["id"] != road_id
    ]
    validate_road(dict(data, roads=other_roads), updated)
    road.update(changes)
    return road


def delete_road(data, road_id):
    """Delete a road only if it is unused.             Story #26, Sprint 3

    Removes and returns the road.
    Errors (ValueError): the road does not exist; it has traffic records;
    it has an active incident.
    """
    raise NotImplementedError("delete_road")


def filter_roads(data, intersection_id=None, min_distance=None, max_distance=None):
    """Filter roads by intersection or distance.       Story #27, Sprint 3

    No filters: all roads. intersection_id matches a road's start or end.
    Output sorted by id.
    Errors (ValueError): unknown intersection; a distance that is not a
    number or is negative; min_distance > max_distance.
    """
    raise NotImplementedError("filter_roads")

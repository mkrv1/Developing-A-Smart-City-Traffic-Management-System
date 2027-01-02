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


def validate_road(data: dict, road: dict) -> bool:
    """Reject duplicate or invalid road data.

    Returns True if the road is valid. Raises ValueError if the road is not
    a dict, a field is missing, the ID or name is empty, the distance is not
    a number in (0, MAX_DISTANCE_KM], start equals end, an intersection does
    not exist, or another road already has this ID.
    """
    if not isinstance(road, dict):
        raise ValueError("Road must be a dictionary.")
    missing = [field for field in ROAD_FIELDS if field not in road]
    if missing:
        raise ValueError("Road is missing: " + ", ".join(missing) + ".")
    if not _is_text(road["id"]):
        raise ValueError("Road ID must be non-empty text.")
    if not _is_text(road["name"]):
        raise ValueError("Road name must be non-empty text.")
    if not _is_number(road["distance"]):
        raise ValueError("Distance must be a number.")
    if not 0 < road["distance"] <= MAX_DISTANCE_KM:
        raise ValueError(
            "Distance must be greater than 0 and at most "
            f"{MAX_DISTANCE_KM} km."
        )
    if road["start"] == road["end"]:
        raise ValueError("A road must connect two different intersections.")
    for key in ("start", "end"):
        if not _intersection_exists(data, road[key]):
            raise ValueError(f"Intersection {road[key]} does not exist.")
    if any(other["id"] == road["id"] for other in data.get("roads", [])):
        raise ValueError(f"Road {road['id']} already exists.")
    return True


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


def delete_road(data: dict, road_id: str) -> dict:
    """Delete a road only if it is unused, and return the deleted road.

    Raises ValueError if the road does not exist, has traffic records, or
    has an active incident.
    """
    road = find_road(data, road_id)
    if road is None:
        raise ValueError(f"Road {road_id} does not exist.")
    if any(record["road_id"] == road_id for record in data.get("traffic", [])):
        raise ValueError(f"Road {road_id} is in use by traffic records.")
    if any(
        incident["road_id"] == road_id and incident.get("active")
        for incident in data.get("incidents", [])
    ):
        raise ValueError(f"Road {road_id} has an active incident.")
    data["roads"].remove(road)
    return road


def filter_roads(
    data: dict,
    intersection_id: Optional[str] = None,
    min_distance: Optional[float] = None,
    max_distance: Optional[float] = None,
) -> list:
    """Filter roads by intersection and/or distance range, sorted by ID.

    With no filters, returns all roads. intersection_id matches a road's
    start or end. Raises ValueError for an unknown intersection, a distance
    that is not a number or is negative, or min_distance > max_distance.
    """
    for label, value in (
        ("Minimum distance", min_distance),
        ("Maximum distance", max_distance),
    ):
        if value is not None:
            if not _is_number(value):
                raise ValueError(f"{label} must be a number.")
            if value < 0:
                raise ValueError(f"{label} cannot be negative.")
    if (
        min_distance is not None
        and max_distance is not None
        and min_distance > max_distance
    ):
        raise ValueError(
            "Minimum distance cannot be greater than maximum distance."
        )
    if intersection_id is not None and not _intersection_exists(
        data, intersection_id
    ):
        raise ValueError(f"Intersection {intersection_id} does not exist.")
    result = []
    for road in list_roads(data):
        if intersection_id is not None and intersection_id not in (
            road["start"],
            road["end"],
        ):
            continue
        if min_distance is not None and road["distance"] < min_distance:
            continue
        if max_distance is not None and road["distance"] > max_distance:
            continue
        result.append(road)
    return result

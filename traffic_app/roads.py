"""Roads and intersections (member A: mkrv1).

STARTER FILE: the function bodies are filled in story by story.
Rules come from docs/data-formats.md. On bad input, raise ValueError
with a clear message. Never read or write files here.

Useful:
    MAX_DISTANCE_KM = 100
    ROAD_FIELDS = ("id", "name", "start", "end", "distance")
"""


def add_road(data, road_id, name, start, end, distance):
    """Add a road.                                     Story #1, Sprint 1

    Appends {"id", "name", "start", "end", "distance"} to data["roads"]
    and returns it.
    Errors (ValueError):
        - road_id or name is empty
        - distance is not a number (bool is not a number) or not in (0, 100]
        - start equals end, or either intersection does not exist
        - another road already has this id
    Sprint 2 (#15): move these checks into validate_road and call it.
    """
    raise NotImplementedError("add_road")


def list_roads(data):
    """List all roads.                                 Story #2, Sprint 1

    Output: all roads sorted by id, or [] if there are none.
    """
    raise NotImplementedError("list_roads")


def find_road(data, road_id):
    """Find a road by ID.                              Story #3, Sprint 1

    Output: the road with this id, or None if there is none.
    Errors (ValueError): road_id is not non-empty text.
    B, C and D all use this: merge it first.
    """
    raise NotImplementedError("find_road")


def add_intersection(data, intersection_id, name):
    """Add an intersection.                            Story #13, Sprint 2

    Appends {"id", "name"} to data["intersections"] and returns it.
    Errors (ValueError): id or name is empty; the id already exists.
    """
    raise NotImplementedError("add_intersection")


def connect_road(data, road_id, start, end):
    """Connect a road to two intersections.            Story #14, Sprint 2

    Sets the road's start and end and returns the road.
    Errors (ValueError): the road does not exist; either intersection does
    not exist; start equals end.
    """
    raise NotImplementedError("connect_road")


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


def update_road(data, road_id, changes):
    """Update a road's details.                        Story #25, Sprint 3

    Only "name", "start", "end" and "distance" may change. Validate the
    changed copy first, so a failed update leaves the road unchanged.
    Returns the updated road.
    Errors (ValueError): the road does not exist; changes is empty or not a
    dict; changes tries to set "id"; an unknown field; the result is invalid.
    """
    raise NotImplementedError("update_road")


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

"""Route suggestions (member D: spn17).

All functions work on the shared ``data`` dict described in
docs/data-formats.md and raise ValueError with a clear message on bad input.
"""

from typing import Optional

from traffic_app.incidents import route_penalty
from traffic_app.roads import find_road, list_roads
from traffic_app.traffic import get_road_traffic

TRAFFIC_FACTOR = {"low": 1.0, "medium": 1.5, "high": 2.0}
NO_DATA_FACTOR = 1.0


def build_road_map(data: dict) -> dict:
    """Return {intersection_id: [(neighbour_id, road_id), ...], ...}.

    Every intersection is a key and roads work both ways. A road whose start
    or end intersection does not exist is skipped.
    """
    road_map = {}
    for intersection in data.get("intersections", []):
        road_map[intersection["id"]] = []
    for road in list_roads(data):
        start, end = road["start"], road["end"]
        if start not in road_map or end not in road_map:
            continue
        road_map[start].append((end, road["id"]))
        road_map[end].append((start, road["id"]))
    return road_map


def find_routes(data, start, end):
    """Find possible routes.                           Story #23, Sprint 2

    Output: list of routes, each a list of road IDs from start to end,
            never visiting an intersection twice. [] if none.
    Errors (ValueError): start or end is not an intersection; start == end.
    Sample data, I1 -> I3: ["R3"], ["R1", "R2"], ["R1", "R5", "R4"], ...
    Sprint 3: also skip roads where route_penalty returns None (blocked).
    """
    raise NotImplementedError("find_routes")


def score_route(data, road_ids):
    """Score a route using distance and traffic.       Story #24, Sprint 2

    score = sum of distance * TRAFFIC_FACTOR[latest level] for each road
            (no traffic data = factor 1.0), rounded to 2 decimals.
    Sprint 3: add route_penalty for each road.
    Errors (ValueError): road_ids is empty; a road does not exist;
                         consecutive roads do not share an intersection.
    """
    raise NotImplementedError("score_route")


def best_route(data, start, end):
    """Suggest the best route.                         Story #34, Sprint 3

    Output: {"roads": [...], "score": n} for the lowest score; a tie goes to
            the route with fewer roads. None if there is no route.
    """
    raise NotImplementedError("best_route")


def alternative_route(data, start, end):
    """Suggest an alternative route.                   Story #35, Sprint 3

    Output: the second-best route in the same format as best_route, or None
            if there are fewer than two routes.
    """
    raise NotImplementedError("alternative_route")


def explain_no_route(data, start, end):
    """Explain why no route is available.              Story #36, Sprint 3

    Output: a message, checked in this order:
        - "Unknown intersection: <id>."
        - "Start and end are the same."
        - "No roads connect <start> and <end>."   (no route even ignoring incidents)
        - "All routes are blocked by incidents."  (routes exist, all blocked)
        - "A route is available."
    """
    raise NotImplementedError("explain_no_route")

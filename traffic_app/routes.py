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


def _walk(
    road_map: dict, end: str, visited: list, roads: list, routes: list
) -> None:
    """Depth-first search: add every route that reaches end to routes."""
    current = visited[-1]
    if current == end:
        routes.append(roads)
        return
    for neighbour, road_id in road_map[current]:
        if neighbour not in visited:
            _walk(
                road_map, end, visited + [neighbour], roads + [road_id], routes
            )


def find_routes(data: dict, start: str, end: str) -> list:
    """Return every route from start to end as a list of road IDs.

    A route never visits an intersection twice and never uses a road blocked
    by an incident. Routes with fewer roads come first. Returns [] if there
    are none. Raises ValueError if start or end is not an intersection, or
    they are the same.
    """
    road_map = build_road_map(data)
    if start not in road_map:
        raise ValueError(f"Unknown intersection: {start}.")
    if end not in road_map:
        raise ValueError(f"Unknown intersection: {end}.")
    if start == end:
        raise ValueError("Start and end are the same.")
    open_map = {}
    for place, links in road_map.items():
        open_map[place] = [
            link for link in links if route_penalty(data, link[1]) is not None
        ]
    routes = []
    _walk(open_map, end, [start], [], routes)
    return sorted(routes, key=lambda route: (len(route), route))


def score_route(data: dict, road_ids: list) -> float:
    """Return a route's score in weighted km. Lower is better.

    Each road adds distance * traffic factor + incident penalty. The total is
    rounded to 2 decimals. Raises ValueError if road_ids is empty, a road does
    not exist or is blocked by an incident, or two consecutive roads do not
    share an intersection.
    """
    if not road_ids:
        raise ValueError("A route needs at least one road.")
    total = 0.0
    previous = None
    for road_id in road_ids:
        road = find_road(data, road_id)
        if road is None:
            raise ValueError(f"Road {road_id} does not exist.")
        if previous is not None and not {
            previous["start"],
            previous["end"],
        } & {road["start"], road["end"]}:
            raise ValueError(
                f"Roads {previous['id']} and {road_id} do not connect."
            )
        penalty = route_penalty(data, road_id)
        if penalty is None:
            raise ValueError(f"Road {road_id} is blocked by an incident.")
        latest = get_road_traffic(data, road_id)
        if latest is None:
            factor = NO_DATA_FACTOR
        else:
            factor = TRAFFIC_FACTOR[latest["level"]]
        total += road["distance"] * factor + penalty
        previous = road
    return round(total, 2)


def _rank_routes(data: dict, start: str, end: str) -> list:
    """Return all routes as {"roads", "score"}, best first."""
    ranked = [
        {"roads": route, "score": score_route(data, route)}
        for route in find_routes(data, start, end)
    ]
    ranked.sort(key=lambda route: (route["score"], len(route["roads"])))
    return ranked


def best_route(data: dict, start: str, end: str) -> Optional[dict]:
    """Return {"roads", "score"} for the lowest score, or None if no route.

    A tie goes to the route with fewer roads. Raises ValueError if start or
    end is not an intersection, or they are the same.
    """
    ranked = _rank_routes(data, start, end)
    if not ranked:
        return None
    return ranked[0]


def alternative_route(data: dict, start: str, end: str) -> Optional[dict]:
    """Return the second-best route, or None if there are fewer than two.

    Raises ValueError if start or end is not an intersection, or they are
    the same.
    """
    ranked = _rank_routes(data, start, end)
    if len(ranked) < 2:
        return None
    return ranked[1]


def explain_no_route(data: dict, start: str, end: str) -> str:
    """Return a message saying why there is no route, or that there is one."""
    road_map = build_road_map(data)
    for place in (start, end):
        if place not in road_map:
            return f"Unknown intersection: {place}."
    if start == end:
        return "Start and end are the same."
    if not find_routes(dict(data, incidents=[]), start, end):
        return f"No roads connect {start} and {end}."
    if not find_routes(data, start, end):
        return "All routes are blocked by incidents."
    return "A route is available."

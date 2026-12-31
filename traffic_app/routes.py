"""Route suggestions (member D: spn17).

STARTER FILE: the function bodies are yours to write.
Rules come from docs/data-formats.md. On bad input, raise ValueError
with a clear message. Never read or write files here.

Useful:
    from traffic_app.traffic import get_road_traffic        # member B
    from traffic_app.incidents import route_penalty         # member C, Sprint 3
    TRAFFIC_FACTOR = {"low": 1.0, "medium": 1.5, "high": 2.0}   # no data = 1.0
"""


def build_road_map(data):
    """Represent road connections for routing.        Story #22, Sprint 2

    Output: {intersection_id: [(neighbour_id, road_id), ...], ...}
        - every intersection is a key, even with no roads ([])
        - roads work both ways: R1 I1-I2 adds (I2, R1) to I1 and (I1, R1) to I2
        - skip a road whose start or end intersection does not exist
    """
    raise NotImplementedError("build_road_map")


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

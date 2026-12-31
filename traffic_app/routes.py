"""Route suggestions."""


def build_road_map(data):
    """Represent road connections for routing."""
    raise NotImplementedError("build_road_map")


def find_routes(data, start, end):
    """Find possible routes."""
    raise NotImplementedError("find_routes")


def score_route(data, road_ids):
    """Score a route using distance and traffic."""
    raise NotImplementedError("score_route")


def best_route(data, start, end):
    """Suggest the best route."""
    raise NotImplementedError("best_route")


def alternative_route(data, start, end):
    """Suggest an alternative route."""
    raise NotImplementedError("alternative_route")


def explain_no_route(data, start, end):
    """Explain why no route is available."""
    raise NotImplementedError("explain_no_route")

"""Roads and intersections."""


def add_road(data, road_id, name, start, end, distance):
    """Add a road."""
    raise NotImplementedError("add_road")


def list_roads(data):
    """List all roads."""
    raise NotImplementedError("list_roads")


def find_road(data, road_id):
    """Find a road by ID."""
    raise NotImplementedError("find_road")


def add_intersection(data, intersection_id, name):
    """Add an intersection."""
    raise NotImplementedError("add_intersection")


def connect_road(data, road_id, start, end):
    """Connect a road to two intersections."""
    raise NotImplementedError("connect_road")


def validate_road(data, road):
    """Reject duplicate or invalid road data."""
    raise NotImplementedError("validate_road")


def update_road(data, road_id, changes):
    """Update a road's details."""
    raise NotImplementedError("update_road")


def delete_road(data, road_id):
    """Delete a road only if it is unused."""
    raise NotImplementedError("delete_road")


def filter_roads(data, intersection_id=None, min_distance=None, max_distance=None):
    """Filter roads by intersection or distance."""
    raise NotImplementedError("filter_roads")

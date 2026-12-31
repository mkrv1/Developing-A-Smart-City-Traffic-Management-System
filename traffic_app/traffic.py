"""Traffic updates and congestion."""


def record_traffic(data, road_id, level, updated_at):
    """Record a traffic update."""
    raise NotImplementedError("record_traffic")


def validate_level(level):
    """Validate a traffic level."""
    raise NotImplementedError("validate_level")


def get_road_traffic(data, road_id):
    """View traffic for one road."""
    raise NotImplementedError("get_road_traffic")


def update_traffic(data, road_id, level, updated_at):
    """Update a road's traffic."""
    raise NotImplementedError("update_traffic")


def congestion_summary(data):
    """Show a congestion summary."""
    raise NotImplementedError("congestion_summary")


def find_roads_without_traffic(data):
    """Handle roads with no traffic update."""
    raise NotImplementedError("find_roads_without_traffic")


def apply_incident_effects(data, road_id):
    """Add incident effects to congestion."""
    raise NotImplementedError("apply_incident_effects")


def rank_congested_roads(data, limit=None):
    """Rank the most congested roads."""
    raise NotImplementedError("rank_congested_roads")


def flag_outdated_traffic(data, now, max_age_minutes):
    """Flag outdated traffic data."""
    raise NotImplementedError("flag_outdated_traffic")

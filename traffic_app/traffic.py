"""Traffic updates and congestion (member B: cbm13).

STARTER FILE: the function bodies are yours to write.
Rules come from docs/data-formats.md. On bad input, raise ValueError
with a clear message. Never read or write files here.

Useful:
    from datetime import datetime
    from traffic_app.roads import find_road      # member A, merged first
    LEVELS = ("low", "medium", "high")
"""


def validate_level(level):
    """Validate a traffic level.                       Story #5, Sprint 1

    Input:  level - anything the operator typed.
    Output: the level trimmed and in lowercase, e.g. " High " -> "high".
    Errors (ValueError):
        - level is None
        - level is not a string
        - level is empty after trimming
        - level is not one of "low", "medium", "high"
    """
    raise NotImplementedError("validate_level")


def record_traffic(data, road_id, level, updated_at):
    """Record a traffic update.                        Story #4, Sprint 1

    Appends {"road_id", "level", "updated_at"} to data["traffic"] and
    returns it. Store the level as returned by validate_level.
    Errors (ValueError):
        - the road does not exist (use find_road)
        - the level is invalid (use validate_level)
        - updated_at is not valid ISO text (datetime.fromisoformat fails)
    Example: record_traffic(data, "R2", "High", "2026-12-31T10:00:00")
    """
    raise NotImplementedError("record_traffic")


def get_road_traffic(data, road_id):
    """View traffic for one road.                      Story #6, Sprint 1

    Output: the road's LATEST traffic record (largest updated_at),
            or None if the road has no records.
    Errors (ValueError): the road does not exist.
    Sample data: R1 has two records; the latest is "medium" at 09:30.
    """
    raise NotImplementedError("get_road_traffic")


def update_traffic(data, road_id, level, updated_at):
    """Update a road's traffic.                        Story #16, Sprint 2

    Replaces the road's latest record with the new level and time, and
    returns the updated record.
    Errors (ValueError):
        - the road does not exist
        - the road has no record yet (message: use record_traffic first)
        - the level or time is invalid
        - updated_at is older than the current latest record
    """
    raise NotImplementedError("update_traffic")


def congestion_summary(data):
    """Show a congestion summary.                      Story #17, Sprint 2

    Uses each road's latest level. Output:
        {"low": n, "medium": n, "high": n, "no_data": n, "status": s}
    status:
        - "no roads"  if there are no roads
        - "heavy"     if at least half of all roads are high
        - "moderate"  if any road is high
        - "light"     otherwise
    """
    raise NotImplementedError("congestion_summary")


def find_roads_without_traffic(data):
    """Handle roads with no traffic update.            Story #18, Sprint 2

    Output: sorted list of road IDs that have no traffic record.
    Sample data: ["R6", "R7"].
    """
    raise NotImplementedError("find_roads_without_traffic")


def apply_incident_effects(data, road_id):
    """Add incident effects to congestion.             Story #28, Sprint 3

    base  = latest level score: low 1, medium 2, high 3, no data 0
    extra = 1 for each ACTIVE incident on this road (read data["incidents"])
    score = base + extra, but never more than 5
    Output: {"road_id": ..., "base": ..., "extra": ..., "score": ...}
    Errors (ValueError): the road does not exist.
    """
    raise NotImplementedError("apply_incident_effects")


def rank_congested_roads(data, limit=None):
    """Rank the most congested roads.                  Story #29, Sprint 3

    Output: list of apply_incident_effects results, highest score first;
            equal scores sorted by road ID. limit=None returns all roads,
            otherwise only the first `limit`.
    Errors (ValueError): limit is not a whole number (bool counts as not),
                         or limit is 0 or less.
    """
    raise NotImplementedError("rank_congested_roads")


def flag_outdated_traffic(data, now, max_age_minutes):
    """Flag outdated traffic data.                     Story #30, Sprint 3

    Output: sorted list of road IDs whose LATEST update is more than
            max_age_minutes older than `now`. Roads with no data are not
            included (find_roads_without_traffic covers those).
    Errors (ValueError): now is not valid ISO text; max_age_minutes is not
                         a number or is 0 or less.
    """
    raise NotImplementedError("flag_outdated_traffic")

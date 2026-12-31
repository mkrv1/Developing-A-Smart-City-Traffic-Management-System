"""Incident reporting and management (member C: mg600).

STARTER FILE: the function bodies are yours to write.
Rules come from docs/data-formats.md. On bad input, raise ValueError
with a clear message. Never read or write files here.

Useful:
    from traffic_app.roads import find_road      # member A, merged first
    SEVERITIES = ("low", "medium", "high")
"""


def validate_incident(data, incident):
    """Validate incident details.                      Story #8, Sprint 1

    Output: True if valid.
    Errors (ValueError):
        - incident is not a dict
        - a field is missing: id, road_id, description, severity, active
        - id is empty, or another incident already has this id
        - the road does not exist (use find_road)
        - description is not text, or shorter than 5 / longer than 200
          characters after trimming
        - severity is not "low", "medium" or "high"
        - active is not True or False
    """
    raise NotImplementedError("validate_incident")


def report_incident(data, incident_id, road_id, description, severity):
    """Report an incident.                             Story #7, Sprint 1

    Builds {"id", "road_id", "description", "severity", "active": True},
    validates it with validate_incident, appends it to data["incidents"]
    and returns it.
    """
    raise NotImplementedError("report_incident")


def list_incidents(data):
    """List all incidents.                             Story #9, Sprint 1

    Output: all incidents sorted by id, or [] if there are none.
    """
    raise NotImplementedError("list_incidents")


def resolve_incident(data, incident_id):
    """Resolve an incident.                            Story #19, Sprint 2

    Sets "active" to False and returns the incident.
    Errors (ValueError): the incident does not exist; it is already resolved.
    """
    raise NotImplementedError("resolve_incident")


def list_active_incidents(data):
    """List active incidents.                          Story #20, Sprint 2

    Output: incidents with active == True, sorted by id.
    Sample data: N1, N2, N4.
    """
    raise NotImplementedError("list_active_incidents")


def filter_incidents(data, road_id=None, severity=None):
    """Filter incidents by road or severity.           Story #21, Sprint 2

    No filters: all incidents. Both filters: an incident must match both.
    Output sorted by id.
    Errors (ValueError): severity given but not a valid severity.
    """
    raise NotImplementedError("filter_incidents")


def route_penalty(data, road_id):
    """Calculate the route penalty caused by incidents. Story #31, Sprint 3

    Looks only at ACTIVE incidents on this road:
        - any active "high" incident -> road is blocked: return None
        - otherwise add 0.5 for each "low" and 1.0 for each "medium"
        - no active incidents -> 0.0
    Errors (ValueError): the road does not exist.
    Member D's routing treats None as "cannot use this road".
    Sample data: R1 -> 1.0, R4 -> None, R6 -> 0.5, R2 -> 0.0 (N3 resolved).
    """
    raise NotImplementedError("route_penalty")


def incident_priority(data, incident_id):
    """Calculate an incident's priority.               Story #32, Sprint 3

    Resolved incident -> "none". Otherwise:
        score = severity weight (low 1, medium 2, high 3)
              + 1 if the road's latest traffic level is "high"
              + 1 if another ACTIVE incident is on the same road
    score 1 -> "low", 2 -> "medium", 3 -> "high", 4 or 5 -> "critical"
    Errors (ValueError): the incident does not exist.
    """
    raise NotImplementedError("incident_priority")


def incident_summary(data):
    """Produce an incident summary.                    Story #33, Sprint 3

    Output:
        {"total": n, "active": n, "resolved": n,
         "active_by_severity": {"low": n, "medium": n, "high": n},
         "roads_affected": sorted list of road IDs with an active incident}
    """
    raise NotImplementedError("incident_summary")

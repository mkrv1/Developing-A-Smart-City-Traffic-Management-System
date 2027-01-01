"""Incident reporting and management (member C: mg600).

All functions work on the shared ``data`` dict described in
docs/data-formats.md and raise ValueError with a clear message on bad input.
"""

from typing import Optional

from traffic_app.roads import find_road
from traffic_app.traffic import get_road_traffic

SEVERITIES = ("low", "medium", "high")
SEVERITY_WEIGHTS = {"low": 1, "medium": 2, "high": 3}
SEVERITY_PENALTIES = {"low": 0.5, "medium": 1.0}
INCIDENT_FIELDS = ("id", "road_id", "description", "severity", "active")
MIN_DESCRIPTION = 5
MAX_DESCRIPTION = 200


def _find_incident(data: dict, incident_id: str) -> dict:
    """Return the incident with this ID, or raise ValueError."""
    for incident in data.get("incidents", []):
        if incident["id"] == incident_id:
            return incident
    raise ValueError(f"Incident {incident_id} does not exist.")


def validate_incident(data: dict, incident: dict) -> bool:
    """Return True if the incident is valid.

    Raises ValueError if it is not a dict, a field is missing, the ID is
    empty or already used, the road does not exist, the trimmed description
    is not 5 to 200 characters, the severity is unknown, or active is not
    True or False.
    """
    if not isinstance(incident, dict):
        raise ValueError("Incident must be a dictionary.")
    missing = [field for field in INCIDENT_FIELDS if field not in incident]
    if missing:
        raise ValueError("Incident is missing: " + ", ".join(missing) + ".")
    if not isinstance(incident["id"], str) or not incident["id"].strip():
        raise ValueError("Incident ID must be non-empty text.")
    if any(
        other["id"] == incident["id"] for other in data.get("incidents", [])
    ):
        raise ValueError(f"Incident {incident['id']} already exists.")
    if find_road(data, incident["road_id"]) is None:
        raise ValueError(f"Road {incident['road_id']} does not exist.")
    if not isinstance(incident["description"], str):
        raise ValueError("Description must be text.")
    if (
        not MIN_DESCRIPTION
        <= len(incident["description"].strip())
        <= MAX_DESCRIPTION
    ):
        raise ValueError(
            f"Description must be {MIN_DESCRIPTION} to {MAX_DESCRIPTION} "
            "characters."
        )
    if incident["severity"] not in SEVERITIES:
        raise ValueError("Severity must be low, medium or high.")
    if not isinstance(incident["active"], bool):
        raise ValueError("Active must be True or False.")
    return True


def report_incident(
    data: dict, incident_id: str, road_id: str, description: str, severity: str
) -> dict:
    """Add a new active incident and return it.

    Raises ValueError if the incident fails validate_incident.
    """
    incident = {
        "id": incident_id,
        "road_id": road_id,
        "description": description,
        "severity": severity,
        "active": True,
    }
    validate_incident(data, incident)
    data.setdefault("incidents", []).append(incident)
    return incident


def list_incidents(data: dict) -> list:
    """Return all incidents sorted by ID ([] if there are none)."""
    return sorted(
        data.get("incidents", []), key=lambda incident: incident["id"]
    )


def resolve_incident(data: dict, incident_id: str) -> dict:
    """Mark an incident as resolved and return it.

    Raises ValueError if the incident does not exist or is already resolved.
    """
    incident = _find_incident(data, incident_id)
    if not incident["active"]:
        raise ValueError(f"Incident {incident_id} is already resolved.")
    incident["active"] = False
    return incident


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


def incident_summary(data: dict) -> dict:
    """Return incident totals, active counts by severity and affected roads."""
    by_severity = {"low": 0, "medium": 0, "high": 0}
    roads_affected = set()
    active = 0
    incidents = list_incidents(data)
    for incident in incidents:
        if incident["active"]:
            active += 1
            by_severity[incident["severity"]] += 1
            roads_affected.add(incident["road_id"])
    return {
        "total": len(incidents),
        "active": active,
        "resolved": len(incidents) - active,
        "active_by_severity": by_severity,
        "roads_affected": sorted(roads_affected),
    }

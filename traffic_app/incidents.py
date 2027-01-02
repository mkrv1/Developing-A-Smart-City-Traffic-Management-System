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


def list_active_incidents(data: dict) -> list:
    """Return active incidents sorted by ID."""
    result = []
    for incident in list_incidents(data):
        if incident["active"]:
            result.append(incident)
    return result


def filter_incidents(
    data: dict, road_id: Optional[str] = None, severity: Optional[str] = None
) -> list:
    """Return incidents matching the road and/or severity, sorted by ID.

    With no filters, returns all incidents. Raises ValueError if severity is
    given but is not a valid severity.
    """
    if severity is not None and severity not in SEVERITIES:
        raise ValueError("Severity must be low, medium or high.")
    result = []
    for incident in list_incidents(data):
        if road_id is not None and incident["road_id"] != road_id:
            continue
        if severity is not None and incident["severity"] != severity:
            continue
        result.append(incident)
    return result


def route_penalty(data: dict, road_id: str) -> Optional[float]:
    """Return the extra km a road's active incidents add to a route.

    Returns None if an active high-severity incident blocks the road.
    Raises ValueError if the road does not exist.
    """
    if find_road(data, road_id) is None:
        raise ValueError(f"Road {road_id} does not exist.")
    penalty = 0.0
    for incident in list_active_incidents(data):
        if incident["road_id"] != road_id:
            continue
        if incident["severity"] == "high":
            return None
        penalty += SEVERITY_PENALTIES[incident["severity"]]
    return penalty


def incident_priority(data: dict, incident_id: str) -> str:
    """Return "none", "low", "medium", "high" or "critical" for an incident.

    A resolved incident is "none". Otherwise the severity weight goes up by 1
    if the road's latest traffic is high, and by 1 if another active incident
    is on the same road. Raises ValueError if the incident does not exist.
    """
    incident = _find_incident(data, incident_id)
    if not incident["active"]:
        return "none"
    score = SEVERITY_WEIGHTS[incident["severity"]]
    latest = get_road_traffic(data, incident["road_id"])
    if latest is not None and latest["level"] == "high":
        score += 1
    same_road = [
        other
        for other in list_active_incidents(data)
        if other["road_id"] == incident["road_id"]
    ]
    if len(same_road) > 1:
        score += 1
    if score == 1:
        return "low"
    if score == 2:
        return "medium"
    if score == 3:
        return "high"
    return "critical"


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

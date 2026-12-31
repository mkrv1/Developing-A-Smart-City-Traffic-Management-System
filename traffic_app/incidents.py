"""Incident reporting and management."""


def report_incident(data, incident_id, road_id, description, severity):
    """Report an incident."""
    raise NotImplementedError("report_incident")


def validate_incident(data, incident):
    """Validate incident details."""
    raise NotImplementedError("validate_incident")


def list_incidents(data):
    """List all incidents."""
    raise NotImplementedError("list_incidents")


def resolve_incident(data, incident_id):
    """Resolve an incident."""
    raise NotImplementedError("resolve_incident")


def list_active_incidents(data):
    """List active incidents."""
    raise NotImplementedError("list_active_incidents")


def filter_incidents(data, road_id=None, severity=None):
    """Filter incidents by road or severity."""
    raise NotImplementedError("filter_incidents")


def route_penalty(data, road_id):
    """Calculate the route penalty caused by incidents."""
    raise NotImplementedError("route_penalty")


def incident_priority(data, incident_id):
    """Calculate an incident's priority."""
    raise NotImplementedError("incident_priority")


def incident_summary(data):
    """Produce an incident summary."""
    raise NotImplementedError("incident_summary")

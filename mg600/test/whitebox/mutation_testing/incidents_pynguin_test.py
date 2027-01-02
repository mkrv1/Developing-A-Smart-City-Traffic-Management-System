#  This file was automatically generated using Pynguin.

import pytest
import sys
import traffic_app.incidents

incidents_ = sys.modules["traffic_app.incidents"]


@pytest.mark.xfail(strict=True)
def test_0():
    var_0 = "{8o+sui(Vb"
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    var_1 = incidents_.report_incident
    incidents_.report_incident(
        data=None, incident_id=False, road_id=var_0, description=var_1, severity=var_1
    )


@pytest.mark.xfail(strict=True)
def test_1():
    var_0 = "active"
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    incidents_.get_road_traffic(data=[], road_id=var_0)


@pytest.mark.xfail(strict=True)
def test_2():
    incidents_.list_active_incidents(data=complex(2402.502529, -3659.4533))


@pytest.mark.xfail(strict=True)
def test_3():
    incidents_.list_incidents(data=None)


@pytest.mark.xfail(strict=True)
def test_4():
    var_0 = incidents_.incident_priority
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    incidents_.incident_summary(data=var_0)


@pytest.mark.xfail(strict=True)
def test_5():
    var_0 = "Add a road and return it.\n\n    Raises ValueError if the road fails validate_road.\n    "
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    incidents_.find_road(data=None, road_id=var_0)


@pytest.mark.xfail(strict=True)
def test_6():
    incidents_.filter_incidents(data=complex(1351.290268, 1245.387105), road_id=1678)


@pytest.mark.xfail(strict=True)
def test_7():
    var_0 = "8"
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    incidents_.resolve_incident(
        data="Text menu (member D: spn17).\n\nThe menu is the only place that asks for input and loads or saves the data\nfile.\n must contain a JSON object.Return apply_incident_effects results, most congested road first.\n\n    Equal scores are sorted by road ID. limit keeps only the first results.\n    Raises ValueError if limit is not a whole number greater than 0.\n    ",
        incident_id=var_0,
    )


@pytest.mark.xfail(strict=True)
def test_8():
    var_0 = "\r/9\tS\nqB'/RZN:.t"
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    incidents_.resolve_incident(data=complex(-1913.438568, 482.0), incident_id=var_0)


@pytest.mark.xfail(strict=True)
def test_9():
    incidents_.filter_incidents(data=4, severity=None)


@pytest.mark.xfail(strict=True)
def test_10():
    var_0 = "severityRoad name must be non-empty text."
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    incidents_.report_incident(
        data=None, incident_id={}, road_id="eiS+SadR8", description=var_0, severity=0.0
    )


@pytest.mark.xfail(strict=True)
def test_11():
    var_0 = list
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    incidents_.list_active_incidents(data=var_0)


@pytest.mark.xfail(strict=True)
def test_12():
    incidents_.list_incidents(data=[1167])


@pytest.mark.xfail(strict=True)
def test_13():
    incidents_.list_active_incidents(data=set())


@pytest.mark.xfail(strict=True)
def test_14():
    var_0 = incidents_.report_incident
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    var_1 = " to 'Recorded 'base"
    incidents_.get_road_traffic(data=var_0, road_id=var_1)


@pytest.mark.xfail(strict=True)
def test_15():
    var_0 = incidents_.validate_incident
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    incidents_.list_incidents(data=var_0)


def test_16():
    with pytest.raises(ValueError):
        incidents_.validate_incident(data=set(), incident=1274.29)


def test_17():
    with pytest.raises(ValueError):
        incidents_.resolve_incident(
            data={"Incident ID must be non-empty text.": -224.83},
            incident_id=b"g\xbd\xc7\xe7\xc9GJq_\x91\xa0#(\x1f\xb2\x1eaf",
        )


@pytest.mark.xfail(strict=True)
def test_18():
    incidents_.list_active_incidents(data=set())


@pytest.mark.xfail(strict=True)
def test_19():
    incidents_.filter_incidents(data=[])


def test_20():
    var_0 = incidents_.route_penalty
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    with pytest.raises(ValueError):
        incidents_.find_road(data=var_0, road_id=100)


@pytest.mark.xfail(strict=True)
def test_21():
    incidents_.filter_incidents(data=True)


def test_22():
    with pytest.raises(ValueError):
        incidents_.validate_incident(data=3, incident="W!w{YrHy556kI0B@0h")


def test_23():
    var_0 = lambda *args, **kwargs: True
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    var_1 = lambda *args, **kwargs: []
    with pytest.raises(ValueError):
        incidents_.filter_incidents(data=var_0, road_id=var_0, severity=var_1)


@pytest.mark.xfail(strict=True)
def test_24():
    var_0 = dict
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    var_1 = " on .Filter roads by intersection and/or distance range, sorted by ID.\n\n    With no filters, returns all roads. intersection_id matches a road's\n    start or end. Raises ValueError for an unknown intersection, a distance\n    that is not a number or is negative, or min_distance > max_distance.\n    .Add a traffic update"
    incidents_.find_road(data=var_0, road_id=var_1)


@pytest.mark.xfail(strict=True)
def test_25():
    incidents_.list_incidents(
        data={
            "Add a road and return it.\n\n    Raises ValueError if the road fails validate_road.\n    ",
            False,
            ";3&",
        }
    )


def test_26():
    with pytest.raises(ValueError):
        incidents_.filter_incidents(data=0, severity=533.16)


@pytest.mark.xfail(strict=True)
def test_27():
    incidents_.list_active_incidents(data=None)


@pytest.mark.xfail(strict=True)
def test_28():
    var_0 = incidents_.incident_summary
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    var_1 = "incidents"
    incidents_.get_road_traffic(data=var_0, road_id=var_1)


@pytest.mark.xfail(strict=True)
def test_29():
    var_0 = object
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    incidents_.incident_priority(data=var_0, incident_id=None)


@pytest.mark.xfail(strict=True)
def test_30():
    var_0 = incidents_.resolve_incident
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    incidents_.find_road(data=var_0, road_id="qe+Gv.]}")


@pytest.mark.xfail(strict=True)
def test_31():
    incidents_.list_incidents(data=-3336.59)


@pytest.mark.xfail(strict=True)
def test_32():
    incidents_.filter_incidents(data=2599.76)


@pytest.mark.xfail(strict=True)
def test_33():
    incidents_.list_active_incidents(data=set())


@pytest.mark.xfail(strict=True)
def test_34():
    var_0 = incidents_.incident_summary
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    incidents_.filter_incidents(data=None, road_id=var_0)


@pytest.mark.xfail(strict=True)
def test_35():
    var_0 = "0\x0cadS:J+VG"
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    incidents_.incident_priority(
        data=b'\x9c=\xcfu\x85(\xb5U\xe9\xa7"y\xc5\x8e\x0e', incident_id=var_0
    )


@pytest.mark.xfail(strict=True)
def test_36():
    var_0 = "40MHk)`ik"
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    var_1 = "Time must be ISO text such as 2026-12-31T09:00:00.wdescriptionwTime must not include a time zone.w does not exist."
    incidents_.report_incident(
        data="3?%caGJc",
        incident_id=None,
        road_id=var_0,
        description=var_1,
        severity=var_1,
    )


@pytest.mark.xfail(strict=True)
def test_37():
    var_0 = int
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    incidents_.resolve_incident(data=var_0, incident_id=var_0)


@pytest.mark.xfail(strict=True)
def test_38():
    incidents_.list_incidents(data=True)


def test_39():
    with pytest.raises(ValueError):
        incidents_.filter_incidents(
            data={"Traffic level must be low, medium or high.": 1203.71}, severity=775
        )


def test_40():
    var_0 = incidents_.list_active_incidents
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    with pytest.raises(ValueError):
        incidents_.find_road(data=var_0, road_id=["'_iM \t*DuM", True])


def test_41():
    var_0 = hash
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    with pytest.raises(ValueError):
        incidents_.find_road(data=var_0, road_id=var_0)


@pytest.mark.xfail(strict=True)
def test_42():
    var_0 = str
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    incidents_.list_incidents(data=var_0)


@pytest.mark.xfail(strict=True)
def test_43():
    var_0 = bytes
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    incidents_.list_active_incidents(data=var_0)


@pytest.mark.xfail(strict=True)
def test_44():
    var_0 = incidents_.report_incident
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    var_1 = "Road must be a dictionary."
    incidents_.find_road(data=var_0, road_id=var_1)


@pytest.mark.xfail(strict=True)
def test_45():
    var_0 = "dZBfVjIv\t"
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    incidents_.get_road_traffic(data=363, road_id=var_0)


@pytest.mark.xfail(strict=True)
def test_46():
    var_0 = abs
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    incidents_.list_active_incidents(data=var_0)


@pytest.mark.xfail(strict=True)
def test_47():
    var_0 = lambda *args, **kwargs: 1
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    incidents_.filter_incidents(data=var_0)


def test_48():
    var_0 = float
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    with pytest.raises(ValueError):
        incidents_.route_penalty(data=None, road_id=var_0)


@pytest.mark.xfail(strict=True)
def test_49():
    incidents_.incident_summary(data="f$VYmW)HgRwMa+#")


def test_50():
    var_0 = incidents_.incident_priority
    assert incidents_.SEVERITIES == ("low", "medium", "high")
    assert incidents_.SEVERITY_WEIGHTS == {"low": 1, "medium": 2, "high": 3}
    assert incidents_.SEVERITY_PENALTIES == {"low": 0.5, "medium": 1.0}
    assert incidents_.INCIDENT_FIELDS == (
        "id",
        "road_id",
        "description",
        "severity",
        "active",
    )
    assert incidents_.MIN_DESCRIPTION == 5
    assert incidents_.MAX_DESCRIPTION == 200
    with pytest.raises(ValueError):
        incidents_.find_road(data=-3258, road_id=var_0)

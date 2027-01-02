#  This file was automatically generated using Pynguin.

import pytest
import sys
import traffic_app.incidents

incidents_ = sys.modules["traffic_app.incidents"]


@pytest.mark.xfail(strict=True)
def test_0():
    var_0 = "{8o+sui(Vb"
    var_1 = incidents_.report_incident
    incidents_.report_incident(
        data=None, incident_id=False, road_id=var_0, description=var_1, severity=var_1
    )


@pytest.mark.xfail(strict=True)
def test_1():
    incidents_.list_active_incidents(data=complex(2402.502529, -3659.4533))


@pytest.mark.xfail(strict=True)
def test_2():
    incidents_.list_incidents(data=None)


@pytest.mark.xfail(strict=True)
def test_3():
    var_0 = incidents_.incident_priority
    incidents_.incident_summary(data=var_0)


@pytest.mark.xfail(strict=True)
def test_4():
    incidents_.filter_incidents(data=complex(1351.290268, 1245.387105), road_id=1678)


@pytest.mark.xfail(strict=True)
def test_5():
    incidents_.filter_incidents(data=4, severity=None)


@pytest.mark.xfail(strict=True)
def test_6():
    var_0 = "severityRoad name must be non-empty text."
    incidents_.report_incident(
        data=None, incident_id={}, road_id="eiS+SadR8", description=var_0, severity=0.0
    )


@pytest.mark.xfail(strict=True)
def test_7():
    var_0 = list
    incidents_.list_active_incidents(data=var_0)


@pytest.mark.xfail(strict=True)
def test_8():
    incidents_.list_incidents(data=[1167])


@pytest.mark.xfail(strict=True)
def test_9():
    incidents_.list_active_incidents(data=set())


@pytest.mark.xfail(strict=True)
def test_10():
    var_0 = incidents_.validate_incident
    incidents_.list_incidents(data=var_0)


def test_11():
    with pytest.raises(ValueError):
        incidents_.validate_incident(data=set(), incident=1274.29)


def test_12():
    with pytest.raises(ValueError):
        incidents_.resolve_incident(
            data={"Incident ID must be non-empty text.": -224.83},
            incident_id=b"g\xbd\xc7\xe7\xc9GJq_\x91\xa0#(\x1f\xb2\x1eaf",
        )


@pytest.mark.xfail(strict=True)
def test_13():
    incidents_.list_active_incidents(data=set())


@pytest.mark.xfail(strict=True)
def test_14():
    incidents_.filter_incidents(data=[])


@pytest.mark.xfail(strict=True)
def test_15():
    incidents_.filter_incidents(data=True)


def test_16():
    with pytest.raises(ValueError):
        incidents_.validate_incident(data=3, incident="W!w{YrHy556kI0B@0h")


def test_17():
    var_0 = lambda *args, **kwargs: True
    var_1 = lambda *args, **kwargs: []
    with pytest.raises(ValueError):
        incidents_.filter_incidents(data=var_0, road_id=var_0, severity=var_1)


@pytest.mark.xfail(strict=True)
def test_18():
    incidents_.list_incidents(
        data={
            "Add a road and return it.\n\n    Raises ValueError if the road fails validate_road.\n    ",
            False,
            ";3&",
        }
    )


def test_19():
    with pytest.raises(ValueError):
        incidents_.filter_incidents(data=0, severity=533.16)


@pytest.mark.xfail(strict=True)
def test_20():
    incidents_.list_active_incidents(data=None)


@pytest.mark.xfail(strict=True)
def test_21():
    incidents_.list_incidents(data=-3336.59)


@pytest.mark.xfail(strict=True)
def test_22():
    incidents_.filter_incidents(data=2599.76)


@pytest.mark.xfail(strict=True)
def test_23():
    incidents_.list_active_incidents(data=set())


@pytest.mark.xfail(strict=True)
def test_24():
    var_0 = incidents_.incident_summary
    incidents_.filter_incidents(data=None, road_id=var_0)


@pytest.mark.xfail(strict=True)
def test_25():
    var_0 = "40MHk)`ik"
    var_1 = "Time must be ISO text such as 2026-12-31T09:00:00.wdescriptionwTime must not include a time zone.w does not exist."
    incidents_.report_incident(
        data="3?%caGJc",
        incident_id=None,
        road_id=var_0,
        description=var_1,
        severity=var_1,
    )


@pytest.mark.xfail(strict=True)
def test_26():
    incidents_.list_incidents(data=True)


def test_27():
    with pytest.raises(ValueError):
        incidents_.filter_incidents(
            data={"Traffic level must be low, medium or high.": 1203.71}, severity=775
        )


@pytest.mark.xfail(strict=True)
def test_28():
    var_0 = str
    incidents_.list_incidents(data=var_0)


@pytest.mark.xfail(strict=True)
def test_29():
    var_0 = bytes
    incidents_.list_active_incidents(data=var_0)


@pytest.mark.xfail(strict=True)
def test_30():
    var_0 = abs
    incidents_.list_active_incidents(data=var_0)


@pytest.mark.xfail(strict=True)
def test_31():
    var_0 = lambda *args, **kwargs: 1
    incidents_.filter_incidents(data=var_0)


@pytest.mark.xfail(strict=True)
def test_32():
    incidents_.incident_summary(data="f$VYmW)HgRwMa+#")

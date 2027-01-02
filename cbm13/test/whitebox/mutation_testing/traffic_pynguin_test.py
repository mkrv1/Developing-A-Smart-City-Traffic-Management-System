#  This file was automatically generated using Pynguin.

import pytest
import sys
import traffic_app.traffic

traffic_ = sys.modules["traffic_app.traffic"]


def test_0():
    var_0 = "(Vba"
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    var_1 = 5102.49
    with pytest.raises(ValueError):
        traffic_.flag_outdated_traffic(data=3, now=var_0, max_age_minutes=var_1)


@pytest.mark.xfail(strict=True)
def test_1():
    traffic_.rank_congested_roads(data=(0.0, "w"), limit=None)


def test_2():
    var_0 = -5096.9
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    with pytest.raises(ValueError):
        traffic_.flag_outdated_traffic(data=(), now=100, max_age_minutes=var_0)


def test_3():
    var_0 = ":^93f>o:,fObLe4:2"
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    with pytest.raises(ValueError):
        traffic_.validate_level(level=var_0)


def test_4():
    var_0 = "Minimum distance.roads. must be a list."
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    with pytest.raises(ValueError):
        traffic_.validate_level(level=var_0)


@pytest.mark.xfail(strict=True)
def test_5():
    var_0 = dict
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    var_1 = "R4P`+R\x0b[{5lV8x`kV&"
    traffic_.get_road_traffic(data=var_0, road_id=var_1)


@pytest.mark.xfail(strict=True)
def test_6():
    var_0 = "Time (e.g. 2026-12-31T09:00:00, blank for now): "
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    traffic_.get_road_traffic(data=[True, 3], road_id=var_0)


@pytest.mark.xfail(strict=True)
def test_7():
    traffic_.rank_congested_roads(data={-1535.27, ""})


@pytest.mark.xfail(strict=True)
def test_8():
    var_0 = lambda *args, **kwargs: [5, 3, True]
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    traffic_.list_roads(data=var_0)


def test_9():
    var_0 = repr
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    with pytest.raises(ValueError):
        traffic_.validate_level(level=var_0)


def test_10():
    var_0 = "oN\x0c\x0c!e7;`X;"
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    with pytest.raises(ValueError):
        traffic_.validate_level(level=var_0)


@pytest.mark.xfail(strict=True)
def test_11():
    var_0 = list
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    traffic_.rank_congested_roads(data=var_0)


@pytest.mark.xfail(strict=True)
def test_12():
    var_0 = repr
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    var_1 = "start"
    traffic_.record_traffic(data=-1, road_id=var_0, level=var_1, updated_at=var_0)


@pytest.mark.xfail(strict=True)
def test_13():
    var_0 = lambda *args, **kwargs: "Pn\x0bRTmvWH%iJX="
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    var_1 = "B0`V<X"
    traffic_.apply_incident_effects(data=var_0, road_id=var_1)


def test_14():
    with pytest.raises(ValueError):
        traffic_.validate_level(level=complex(7.6702861, -902.576))


def test_15():
    with pytest.raises(ValueError):
        traffic_.flag_outdated_traffic(
            data=[], now={" already exists.": True}, max_age_minutes="8RBA%"
        )


@pytest.mark.xfail(strict=True)
def test_16():
    var_0 = " must be a list.,A route is available."
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    traffic_.get_road_traffic(data=-1014.36, road_id=var_0)


@pytest.mark.xfail(strict=True)
def test_17():
    var_0 = traffic_.flag_outdated_traffic
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    traffic_.apply_incident_effects(data=var_0, road_id=var_0)


def test_18():
    var_0 = bytes
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    with pytest.raises(ValueError):
        traffic_.update_traffic(
            data=None, road_id=complex(1929.4, -1072.811653), level=[], updated_at=var_0
        )


@pytest.mark.xfail(strict=True)
def test_19():
    var_0 = "Roads and intersections (member A: mkrv1).\n\nAll functions work on the shared ``data`` dict described in\ndocs/data-formats.md and raise ValueError with a clear message on bad input.\n"
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    traffic_.apply_incident_effects(data=True, road_id=var_0)


def test_20():
    var_0 = traffic_.get_road_traffic
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    var_1 = "View congestion summary:Road :Recorded "
    with pytest.raises(ValueError):
        traffic_.update_traffic(data=var_0, road_id=None, level=var_1, updated_at=var_1)


@pytest.mark.xfail(strict=True)
def test_21():
    var_0 = traffic_.apply_incident_effects
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    traffic_.apply_incident_effects(data=None, road_id=var_0)


def test_22():
    var_0 = "\r&%HNw"
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    with pytest.raises(ValueError):
        traffic_.validate_level(level=var_0)


def test_23():
    var_0 = '&k^o=J=`"2~'
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    with pytest.raises(ValueError):
        traffic_.validate_level(level=var_0)


def test_24():
    var_0 = 'ywT\n\x0cJ;FbD3"'
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    var_1 = lambda *args, **kwargs: []
    with pytest.raises(ValueError):
        traffic_.update_traffic(data={}, road_id=var_0, level=var_1, updated_at=())


@pytest.mark.xfail(strict=True)
def test_25():
    var_0 = repr
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    traffic_.get_road_traffic(data=var_0, road_id=var_0)


@pytest.mark.xfail(strict=True)
def test_26():
    var_0 = traffic_.find_roads_without_traffic
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    traffic_.get_road_traffic(data=var_0, road_id="nI-aa*mxpxF`")


def test_27():
    var_0 = "J9Q6U"
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    with pytest.raises(ValueError):
        traffic_.validate_level(level=var_0)


@pytest.mark.xfail(strict=True)
def test_28():
    var_0 = ""
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    traffic_.get_road_traffic(data=b"-", road_id=var_0)


def test_29():
    var_0 = object
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    with pytest.raises(ValueError):
        traffic_.find_road(data=False, road_id=var_0)


def test_30():
    var_0 = 8.49
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    with pytest.raises(ValueError):
        traffic_.flag_outdated_traffic(data=None, now=[], max_age_minutes=var_0)


@pytest.mark.xfail(strict=True)
def test_31():
    var_0 = bool
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    traffic_.congestion_summary(data=var_0)


@pytest.mark.xfail(strict=True)
def test_32():
    var_0 = traffic_.apply_incident_effects
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    traffic_.find_roads_without_traffic(data=var_0)


@pytest.mark.xfail(strict=True)
def test_33():
    traffic_.rank_congested_roads(data=complex(430.71, 2026.086862))


@pytest.mark.xfail(strict=True)
def test_34():
    traffic_.rank_congested_roads(data=-297.37)


@pytest.mark.xfail(strict=True)
def test_35():
    traffic_.rank_congested_roads(data=True)


@pytest.mark.xfail(strict=True)
def test_36():
    var_0 = complex
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    traffic_.apply_incident_effects(data=var_0, road_id=310)


@pytest.mark.xfail(strict=True)
def test_37():
    traffic_.rank_congested_roads(data=2055.25)


def test_38():
    var_0 = traffic_.flag_outdated_traffic
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    var_1 = " cannot be negative..Time must be ISO text such as 2026-12-31T09:00:00."
    var_2 = "\x0bxkH=#G'_iM \t"
    with pytest.raises(ValueError):
        traffic_.update_traffic(
            data=var_0, road_id=var_0, level=var_1, updated_at=var_2
        )


def test_39():
    var_0 = traffic_.flag_outdated_traffic
    assert traffic_.LEVELS == ("low", "medium", "high")
    assert traffic_.LEVEL_SCORES == {"low": 1, "medium": 2, "high": 3}
    assert traffic_.MAX_CONGESTION_SCORE == 5
    with pytest.raises(ValueError):
        traffic_.flag_outdated_traffic(
            data=b"%\x01\x95\x98\xa2",
            now="Save all records to a JSON file, creating its folder if needed.\n\n    Raises ValueError if ``data`` is not a dict or is missing one of the\n    four lists.\n    .Unknown intersection: .light.Add a traffic update",
            max_age_minutes=var_0,
        )


@pytest.mark.xfail(strict=True)
def test_40():
    traffic_.rank_congested_roads(data=complex(458.1, 464.89))

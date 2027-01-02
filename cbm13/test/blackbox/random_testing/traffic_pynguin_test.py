#  This file was automatically generated using Pynguin.

import pytest
import sys
import traffic_app.traffic

traffic_ = sys.modules["traffic_app.traffic"]


def test_0():
    var_0 = "(Vba"
    var_1 = 5102.49
    with pytest.raises(ValueError):
        traffic_.flag_outdated_traffic(data=3, now=var_0, max_age_minutes=var_1)


@pytest.mark.xfail(strict=True)
def test_1():
    traffic_.rank_congested_roads(data=(0.0, "w"), limit=None)


def test_2():
    var_0 = -5096.9
    with pytest.raises(ValueError):
        traffic_.flag_outdated_traffic(data=(), now=100, max_age_minutes=var_0)


def test_3():
    var_0 = ":^93f>o:,fObLe4:2"
    with pytest.raises(ValueError):
        traffic_.validate_level(level=var_0)


def test_4():
    var_0 = "Minimum distance.roads. must be a list."
    with pytest.raises(ValueError):
        traffic_.validate_level(level=var_0)


@pytest.mark.xfail(strict=True)
def test_5():
    traffic_.rank_congested_roads(data={-1535.27, ""})


def test_6():
    var_0 = repr
    with pytest.raises(ValueError):
        traffic_.validate_level(level=var_0)


def test_7():
    var_0 = "oN\x0c\x0c!e7;`X;"
    with pytest.raises(ValueError):
        traffic_.validate_level(level=var_0)


@pytest.mark.xfail(strict=True)
def test_8():
    var_0 = list
    traffic_.rank_congested_roads(data=var_0)


@pytest.mark.xfail(strict=True)
def test_9():
    var_0 = repr
    var_1 = "start"
    traffic_.record_traffic(data=-1, road_id=var_0, level=var_1, updated_at=var_0)


def test_10():
    with pytest.raises(ValueError):
        traffic_.validate_level(level=complex(7.6702861, -902.576))


def test_11():
    with pytest.raises(ValueError):
        traffic_.flag_outdated_traffic(
            data=[], now={" already exists.": True}, max_age_minutes="8RBA%"
        )


def test_12():
    var_0 = "\r&%HNw"
    with pytest.raises(ValueError):
        traffic_.validate_level(level=var_0)


def test_13():
    var_0 = '&k^o=J=`"2~'
    with pytest.raises(ValueError):
        traffic_.validate_level(level=var_0)


def test_14():
    var_0 = 'ywT\n\x0cJ;FbD3"'
    var_1 = lambda *args, **kwargs: []
    with pytest.raises(ValueError):
        traffic_.update_traffic(data={}, road_id=var_0, level=var_1, updated_at=())


def test_15():
    var_0 = "J9Q6U"
    with pytest.raises(ValueError):
        traffic_.validate_level(level=var_0)


def test_16():
    var_0 = 8.49
    with pytest.raises(ValueError):
        traffic_.flag_outdated_traffic(data=None, now=[], max_age_minutes=var_0)


@pytest.mark.xfail(strict=True)
def test_17():
    traffic_.rank_congested_roads(data=complex(430.71, 2026.086862))


@pytest.mark.xfail(strict=True)
def test_18():
    traffic_.rank_congested_roads(data=-297.37)


@pytest.mark.xfail(strict=True)
def test_19():
    traffic_.rank_congested_roads(data=True)


@pytest.mark.xfail(strict=True)
def test_20():
    traffic_.rank_congested_roads(data=2055.25)


def test_21():
    var_0 = traffic_.flag_outdated_traffic
    with pytest.raises(ValueError):
        traffic_.flag_outdated_traffic(
            data=b"%\x01\x95\x98\xa2",
            now="Save all records to a JSON file, creating its folder if needed.\n\n    Raises ValueError if ``data`` is not a dict or is missing one of the\n    four lists.\n    .Unknown intersection: .light.Add a traffic update",
            max_age_minutes=var_0,
        )


@pytest.mark.xfail(strict=True)
def test_22():
    traffic_.rank_congested_roads(data=complex(458.1, 464.89))

#  This file was automatically generated using Pynguin.

import pytest
import sys
import traffic_app.routes

routes_ = sys.modules["traffic_app.routes"]


def test_0():
    var_0 = "Add a road and return it.\n\n    Raises ValueError if the road fails validate_road.\n    w cannot be negative.w to wDescription must be text."
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_1 = "I[Ox}9\rk.v q5"
    var_2 = routes_.explain_no_route(data={}, start=var_0, end=var_1)
    assert (
        var_2
        == "Unknown intersection: Add a road and return it.\n\n    Raises ValueError if the road fails validate_road.\n    w cannot be negative.w to wDescription must be text.."
    )


@pytest.mark.xfail(strict=True)
def test_1():
    var_0 = "The new time is older than the latest record.'w' is not available yet."
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    routes_.best_route(
        data={"total": 4924, "Data is missing the '": "Y*cJTE;>q)"},
        start=0.5,
        end=var_0,
    )


@pytest.mark.xfail(strict=True)
def test_2():
    var_0 = routes_.score_route
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_1 = "Road ID (e.g. R1): "
    routes_.explain_no_route(
        data=b"\xcb+Um\xd0\x0f\x19\xc8%\xda\xb28", start=var_0, end=var_1
    )


@pytest.mark.xfail(strict=True)
def test_3():
    var_0 = lambda *args, **kwargs: -1
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_1 = "8s9?CITn"
    routes_.alternative_route(data=var_0, start=var_1, end=None)


@pytest.mark.xfail(strict=True)
def test_4():
    var_0 = "<idpWM"
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    routes_.explain_no_route(
        data={"-\x0clToJe8", -457, -923.78}, start=var_0, end=(-2202.11,)
    )


@pytest.mark.xfail(strict=True)
def test_5():
    var_0 = "level:high"
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    routes_.find_routes(data=set(), start=var_0, end={1152.9, 1171, -3244})


@pytest.mark.xfail(strict=True)
def test_6():
    routes_.score_route(data=[], road_ids=-2460.95)


@pytest.mark.xfail(strict=True)
def test_7():
    var_0 = "Y\x0cj"
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    routes_.best_route(data=None, start=var_0, end=var_0)


@pytest.mark.xfail(strict=True)
def test_8():
    var_0 = tuple
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_1 = "%o4"
    routes_.explain_no_route(data={4220, False}, start=var_0, end=var_1)


@pytest.mark.xfail(strict=True)
def test_9():
    var_0 = lambda *args, **kwargs: "rtb\x0c=\x0c#`&R#DeiS+Sa"
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_1 = "Update a road's name, start, end or distance and return the road.\n\n    The changed road is validated before anything is changed, so a failed\n    update leaves the road as it was. Raises ValueError if the road does not\n    exist, changes is empty or not a dict, it tries to change the ID, it has\n    an unknown field, or the result is not a valid road.\n    "
    routes_.best_route(data=var_0, start=var_0, end=var_1)


@pytest.mark.xfail(strict=True)
def test_10():
    var_0 = lambda *args, **kwargs: ""
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    routes_.best_route(
        data=complex(3737.5, -608.25), start=var_0, end=b"!\x07\xf75\\Uy\xf5J"
    )


@pytest.mark.xfail(strict=True)
def test_11():
    var_0 = lambda *args, **kwargs: []
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    routes_.alternative_route(data=797, start=(), end=var_0)


@pytest.mark.xfail(strict=True)
def test_12():
    var_0 = "dze*:"
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    routes_.find_routes(data=None, start=set(), end=var_0)


@pytest.mark.xfail(strict=True)
def test_13():
    var_0 = lambda *args, **kwargs: True
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    routes_.find_routes(data=(), start=var_0, end=var_0)


@pytest.mark.xfail(strict=True)
def test_14():
    var_0 = "8^a^ \\O0K5e<0y>`"
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    routes_.find_road(data=True, road_id=var_0)


def test_15():
    var_0 = abs
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        routes_.find_routes(data={}, start=var_0, end=var_0)


@pytest.mark.xfail(strict=True)
def test_16():
    var_0 = "t2f;|cm~"
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    routes_.best_route(
        data=b"\xc1\xe2\xd4d\n\xf5.?}8 \xd7\xdeG\xefZQ\xfe",
        start="|B\x0cU$:",
        end=var_0,
    )


def test_17():
    var_0 = "=ZA-lh1)#FK"
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_1 = "Road "
    with pytest.raises(ValueError):
        routes_.find_routes(data={}, start=var_0, end=var_1)


@pytest.mark.xfail(strict=True)
def test_18():
    var_0 = lambda *args, **kwargs: []
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    routes_.find_routes(data={"2J,(7~=jJ", 0, 0}, start=var_0, end=var_0)


@pytest.mark.xfail(strict=True)
def test_19():
    var_0 = lambda *args, **kwargs: 1793
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_1 = "1D&A)Y4\x0b',)x"
    routes_.alternative_route(data=var_0, start=var_1, end=var_1)


@pytest.mark.xfail(strict=True)
def test_20():
    var_0 = 'F"P/Tl0i+'
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    routes_.best_route(
        data={
            "\nSmart City Traffic Management System": 2917.74,
            ", medium ": "status.Maximum age must be a number..Error: ",
            "Goodbye.": 0,
        },
        start=var_0,
        end=var_0,
    )


@pytest.mark.xfail(strict=True)
def test_21():
    var_0 = "Q\\i/iPD$"
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_1 = lambda *args, **kwargs: -691
    routes_.find_routes(data=True, start=var_0, end=var_1)


def test_22():
    with pytest.raises(ValueError):
        routes_.find_routes(
            data={"Goodbye.": -268, "City traffic: ": True, ". Priority: ": True},
            start=(),
            end=None,
        )


@pytest.mark.xfail(strict=True)
def test_23():
    routes_.score_route(data=[-554.41, False], road_ids={"level": -545.26})


@pytest.mark.xfail(strict=True)
def test_24():
    var_0 = tuple
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    routes_.best_route(data=var_0, start=745, end=())


@pytest.mark.xfail(strict=True)
def test_25():
    var_0 = bool
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    routes_.best_route(data=var_0, start=None, end=var_0)


def test_26():
    with pytest.raises(ValueError):
        routes_.score_route(
            data=complex(3103.0948566, -1322.22519),
            road_ids=b"\xdex:\xa7\xb5_\xa1\xea[nG[\xf9f\xc4\xc4\xb6",
        )


@pytest.mark.xfail(strict=True)
def test_27():
    var_0 = lambda *args, **kwargs: True
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_1 = bool
    routes_.score_route(data=var_0, road_ids=var_1)


@pytest.mark.xfail(strict=True)
def test_28():
    var_0 = repr
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    routes_.list_roads(data=var_0)


@pytest.mark.xfail(strict=True)
def test_29():
    var_0 = lambda *args, **kwargs: True
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    routes_.find_routes(data=var_0, start=set(), end=var_0)


@pytest.mark.xfail(strict=True)
def test_30():
    var_0 = "SuwZYit"
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    routes_.alternative_route(data=[], start=False, end=var_0)


@pytest.mark.xfail(strict=True)
def test_31():
    var_0 = "Replace the level and time of a road's latest record and return it.\n\n    Raises ValueError if the road does not exist or has no record yet, the\n    level or time is invalid, or the time is older than the latest record.\n    A failed update changes nothing.\n    - at -active-Data is missing the '"
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    routes_.best_route(data=4, start=var_0, end=var_0)


@pytest.mark.xfail(strict=True)
def test_32():
    var_0 = lambda *args, **kwargs: ["", 1650.89, -2159.11]
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    routes_.explain_no_route(
        data=var_0, start=-804.45, end=(-192, "$LjXxe.VzsMN\t#Ht.x")
    )


@pytest.mark.xfail(strict=True)
def test_33():
    var_0 = (
        lambda *args, **kwargs: "Return a traffic level trimmed and in lowercase.\n\n    Raises ValueError if level is None, not text, empty, or not one of LEVELS.\n    wAdd a road and return it.\n\n    Raises ValueError if the road fails validate_road.\n    w (score "
    )
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_1 = "Show the menu until the operator exits, saving after every option.\n\n    Starts from the working copy, or from the sample data on the first run.\n    A ValueError is printed and the menu is shown again.\n    ,high, cannot be negative.,Traffic level must be text."
    routes_.alternative_route(data=var_0, start=var_1, end=var_1)


@pytest.mark.xfail(strict=True)
def test_34():
    var_0 = "@A6{v_%hx/7NRz-sw"
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    routes_.best_route(
        data=b"\xffR,K=\xa0o\xac\xb2I\x08\x05\xd5\x02\xa3", start=None, end=var_0
    )


@pytest.mark.xfail(strict=True)
def test_35():
    var_0 = lambda *args, **kwargs: False
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_1 = "v\r*g-"
    routes_.best_route(data=var_0, start=True, end=var_1)


@pytest.mark.xfail(strict=True)
def test_36():
    var_0 = "-P`#C]\n+uoTr"
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_1 = "\n'\x0c#?YHxTCW@&6~o"
    routes_.find_routes(data=complex(-1059.43175, 3571.06942), start=var_0, end=var_1)


@pytest.mark.xfail(strict=True)
def test_37():
    var_0 = "Add a road and return it.\n\n    Raises ValueError if the road fails validate_road.\n    w cannot be negative.w to wDescription must be text."
    assert routes_.TRAFFIC_FACTOR == {"low": 1.0, "medium": 1.5, "high": 2.0}
    assert routes_.NO_DATA_FACTOR == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_1 = "I[Ox}9\rk.v q5"
    var_2 = routes_.explain_no_route(data={}, start=var_0, end=var_1)
    assert (
        var_2
        == "Unknown intersection: Add a road and return it.\n\n    Raises ValueError if the road fails validate_road.\n    w cannot be negative.w to wDescription must be text.."
    )
    routes_.build_road_map(data=var_2)

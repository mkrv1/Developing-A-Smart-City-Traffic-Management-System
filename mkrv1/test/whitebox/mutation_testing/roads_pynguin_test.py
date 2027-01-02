#  This file was automatically generated using Pynguin.

import pytest
import sys
import traffic_app.roads

roads_ = sys.modules["traffic_app.roads"]


@pytest.mark.xfail(strict=True)
def test_0():
    var_0 = " is not available yet."
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    roads_.delete_road(data='z%ur].R-zV"[?`Ja', road_id=var_0)


@pytest.mark.xfail(strict=True)
def test_1():
    var_0 = complex
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    var_1 = "]"
    roads_.find_road(data=var_0, road_id=var_1)


@pytest.mark.xfail(strict=True)
def test_2():
    roads_.list_roads(data=())


@pytest.mark.xfail(strict=True)
def test_3():
    var_0 = 'Return {"roads", "score"} for the lowest score, or None if no route.\n\n    A tie goes to the route with fewer roads. Raises ValueError if start or\n    end is not an intersection, or they are the same.\n    '
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    roads_.find_road(data=1790, road_id=var_0)


@pytest.mark.xfail(strict=True)
def test_4():
    var_0 = "l"
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    roads_.find_road(data=None, road_id=var_0)


@pytest.mark.xfail(strict=True)
def test_5():
    var_0 = hash
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    var_1 = "Maximum age must be greater than 0.whighwno roadswIncident reporting and management (member C: mg600).\n\nAll functions work on the shared ``data`` dict described in\ndocs/data-formats.md and raise ValueError with a clear message on bad input.\n"
    roads_.connect_road(data=var_0, road_id=var_1, start=(), end=var_0)


def test_6():
    var_0 = roads_.validate_road
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    var_1 = "\t"
    with pytest.raises(ValueError):
        roads_.connect_road(data=var_0, road_id=True, start=var_0, end=var_1)


def test_7():
    var_0 = tuple
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    with pytest.raises(ValueError):
        roads_.find_road(data=1, road_id=var_0)


@pytest.mark.xfail(strict=True)
def test_8():
    var_0 = roads_.update_road
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    roads_.list_roads(data=var_0)


def test_9():
    var_0 = set
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    var_1 = "New incident ID (e.g. N5): "
    with pytest.raises(ValueError):
        roads_.add_intersection(data=var_0, intersection_id=var_1, name=var_0)


def test_10():
    with pytest.raises(ValueError):
        roads_.find_road(data=200, road_id=[0.5, -1, 618.7])


def test_11():
    with pytest.raises(ValueError):
        roads_.find_road(data=(";", 984.32, 1), road_id=None)


@pytest.mark.xfail(strict=True)
def test_12():
    var_0 = "%o4"
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    roads_.add_intersection(data=3148.61, intersection_id=var_0, name=var_0)


@pytest.mark.xfail(strict=True)
def test_13():
    roads_.filter_roads(data="iS+")


@pytest.mark.xfail(strict=True)
def test_14():
    roads_.list_roads(data=[3233.18])


def test_15():
    var_0 = roads_.connect_road
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    with pytest.raises(ValueError):
        roads_.validate_road(data=False, road=var_0)


@pytest.mark.xfail(strict=True)
def test_16():
    var_0 = ". "
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    roads_.find_road(data=2757.42, road_id=var_0)


def test_17():
    var_0 = lambda *args, **kwargs: "RC)R"
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    var_1 = "Q1R~FUqLBYbn"
    with pytest.raises(ValueError):
        roads_.connect_road(
            data=b"N(`\xe5%\xf2 \xcd9P\x82><\xc1/J_k\xa9",
            road_id=var_0,
            start=0,
            end=var_1,
        )


@pytest.mark.xfail(strict=True)
def test_18():
    var_0 = abs
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    roads_.list_roads(data=var_0)


def test_19():
    var_0 = roads_.validate_road
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    with pytest.raises(ValueError):
        roads_.find_road(data=var_0, road_id=var_0)


def test_20():
    var_0 = ""
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    with pytest.raises(ValueError):
        roads_.delete_road(data=complex(430.5185125, 2008.23), road_id=var_0)


@pytest.mark.xfail(strict=True)
def test_21():
    roads_.filter_roads(data=None, intersection_id="8RBA%")


def test_22():
    var_0 = "U"
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    with pytest.raises(ValueError):
        roads_.add_intersection(
            data=complex(1320.1, -2013.24), intersection_id={1856.85}, name=var_0
        )


def test_23():
    with pytest.raises(ValueError):
        roads_.filter_roads(
            data=[],
            min_distance={
                "Return the road with this ID, or None if there is no such road.\n\n    Raises ValueError if road_id is not non-empty text.\n    ": 0
            },
        )


def test_24():
    with pytest.raises(ValueError):
        roads_.filter_roads(data=complex(1557.254, -764.219156), min_distance={})


@pytest.mark.xfail(strict=True)
def test_25():
    var_0 = "Active must be True or False.wA road must connect two different intersections.w > wReturn a road's latest traffic record, or None if it has none.\n\n    If two records have the same time, the one recorded last is returned.\n    Raises ValueError if the road does not exist.\n    "
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    roads_.connect_road(
        data=299.03,
        road_id=var_0,
        start=var_0,
        end={
            'Return {"roads", "score"} for the lowest score, or None if no route.\n\n    A tie goes to the route with fewer roads. Raises ValueError if start or\n    end is not an intersection, or they are the same.\n    ': True,
            "City traffic: ": 296,
            "roads": "Run a menu option and return the message to print.\n\n    Raises ValueError if choice is not in OPTIONS. ValueErrors from the\n    features pass up to show_menu.\n    .Traffic level is required.",
        },
    )


@pytest.mark.xfail(strict=True)
def test_26():
    var_0 = '[" Z('
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    roads_.add_intersection(data=set(), intersection_id=var_0, name=var_0)


@pytest.mark.xfail(strict=True)
def test_27():
    roads_.list_roads(data=b'\xf8\xa9l"\xe4\xec7ro$[O')


def test_28():
    var_0 = complex
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    var_2 = " \nPHy"
    with pytest.raises(ValueError):
        roads_.add_intersection(data=var_0, intersection_id=set(), name=var_2)


def test_29():
    var_0 = "jG\t1-"
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    with pytest.raises(ValueError):
        roads_.add_intersection(data="qe+Gv.]}", intersection_id=var_0, name=2866.86)


def test_30():
    var_0 = "Traffic level is required."
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    with pytest.raises(ValueError):
        roads_.connect_road(
            data="DA1S\x0c|zx",
            road_id=3,
            start=complex(-1074.107374, -3406.78452),
            end=var_0,
        )


def test_31():
    var_0 = roads_.add_intersection
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    with pytest.raises(ValueError):
        roads_.add_intersection(data=var_0, intersection_id=var_0, name=var_0)


@pytest.mark.xfail(strict=True)
def test_32():
    var_0 = object
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    roads_.list_roads(data=var_0)


def test_33():
    with pytest.raises(ValueError):
        roads_.find_road(data=complex(-901.0, -3123.0), road_id=[200, "x%Wj\nV)j"])


@pytest.mark.xfail(strict=True)
def test_34():
    roads_.list_roads(data=())


@pytest.mark.xfail(strict=True)
def test_35():
    roads_.list_roads(data=True)


@pytest.mark.xfail(strict=True)
def test_36():
    roads_.list_roads(data=None)


@pytest.mark.xfail(strict=True)
def test_37():
    var_0 = bool
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    roads_.list_roads(data=var_0)


@pytest.mark.xfail(strict=True)
def test_38():
    var_0 = "Time must be ISO text such as 2026-12-31T09:00:00.'Return sorted IDs of roads whose latest record is too old.\n\n    Too old means more than max_age_minutes before now. Roads with no data\n    are not included. Raises ValueError if now is not valid ISO text or\n    max_age_minutes is not a number greater than 0.\n    'moderate"
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    roads_.add_intersection(data=None, intersection_id=var_0, name="M \t*")


def test_39():
    with pytest.raises(ValueError):
        roads_.find_road(
            data=complex(-307.5, -2621.59124), road_id={"resolved": False, "total": 3}
        )


@pytest.mark.xfail(strict=True)
def test_40():
    var_0 = "Minimum distance cannot be greater than maximum distance..Please type a number from 1 to 5."
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    roads_.add_intersection(data=363, intersection_id=var_0, name=var_0)


def test_41():
    var_0 = roads_.update_road
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    with pytest.raises(ValueError):
        roads_.filter_roads(
            data=var_0,
            intersection_id=b"\xdex:\xa7\xb5_\xa1\xea[nG[\xf9f\xc4\xc4\xb6",
            min_distance=var_0,
        )


def test_42():
    with pytest.raises(ValueError):
        roads_.delete_road(data=[2617.29, "tE%^0bYEOtT6,\x0b5"], road_id=0)


def test_43():
    var_0 = float
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    with pytest.raises(ValueError):
        roads_.delete_road(data=None, road_id=var_0)


@pytest.mark.xfail(strict=True)
def test_44():
    var_0 = "Show the menu until the operator exits, saving after every option.\n\n    Starts from the working copy, or from the sample data on the first run.\n    A ValueError is printed and the menu is shown again.\n     heavy Road ID (e.g. R1): "
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    roads_.add_intersection(
        data=complex(-3022.464376, 604.152251), intersection_id=var_0, name=var_0
    )


@pytest.mark.xfail(strict=True)
def test_45():
    var_0 = "DM('8a:~\"\n1qR;\n"
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    roads_.add_intersection(data=False, intersection_id=var_0, name=var_0)


@pytest.mark.xfail(strict=True)
def test_46():
    var_0 = "xNeIBL;>"
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    var_1 = "high"
    var_2 = int
    roads_.connect_road(
        data=b"\xc2$\xe2\x07\x1e", road_id=var_0, start=var_1, end=var_2
    )


def test_47():
    var_0 = bytes
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    var_1 = "_[tPp"
    with pytest.raises(ValueError):
        roads_.connect_road(data=var_0, road_id=var_0, start=var_1, end=var_1)


@pytest.mark.xfail(strict=True)
def test_48():
    roads_.filter_roads(data=-1225.07)


def test_49():
    var_0 = lambda *args, **kwargs: -84
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    with pytest.raises(ValueError):
        roads_.filter_roads(
            data={False, False}, intersection_id=var_0, max_distance=var_0
        )


@pytest.mark.xfail(strict=True)
def test_50():
    var_0 = "sample_data.json-Save all records to a JSON file, creating its folder if needed.\n\n    Raises ValueError if ``data`` is not a dict or is missing one of the\n    four lists.\n    "
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    var_1 = "Incident ID must be non-empty text.Save all records to a JSON file, creating its folder if needed.\n\n    Raises ValueError if ``data`` is not a dict or is missing one of the\n    four lists.\n    , high "
    roads_.connect_road(data=176.97, road_id=var_0, start=-3939.05, end=var_1)


def test_51():
    with pytest.raises(ValueError):
        roads_.find_road(data={}, road_id=2)


def test_52():
    var_0 = "Return a road's latest traffic record, or None if it has none.\n\n    If two records have the same time, the one recorded last is returned.\n    Raises ValueError if the road does not exist.\n    -Maximum distance"
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    with pytest.raises(ValueError):
        roads_.add_intersection(
            data={"Distance must be a number.": 569}, intersection_id=(), name=var_0
        )


@pytest.mark.xfail(strict=True)
def test_53():
    roads_.list_roads(data=complex(650.351823, 318.5))


@pytest.mark.xfail(strict=True)
def test_54():
    roads_.filter_roads(data="active_by_severitynone' in ")


@pytest.mark.xfail(strict=True)
def test_55():
    var_0 = object
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    roads_.list_roads(data=var_0)


@pytest.mark.xfail(strict=True)
def test_56():
    var_0 = roads_.connect_road
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    var_1 = 'v{b("qBNy$pJQE~25op'
    var_2 = "_!RE]\t``N"
    roads_.add_road(
        data=(
            "MBurwu'.LWu",
            False,
            "Return the second-best route, or None if there are fewer than two.\n\n    Raises ValueError if start or end is not an intersection, or they are\n    the same.\n    ",
        ),
        road_id=var_0,
        name=var_0,
        start=var_1,
        end=var_2,
        distance=var_0,
    )


def test_57():
    with pytest.raises(ValueError):
        roads_.update_road(
            data=complex(-3102.0504, 313.144897),
            road_id=(),
            changes=complex(1063.7769, 2848.9131),
        )


@pytest.mark.xfail(strict=True)
def test_58():
    var_0 = "Error: . > .No roads connect "
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    roads_.delete_road(data=1602.84, road_id=var_0)


def test_59():
    var_0 = lambda *args, **kwargs: [-182, "j@4D;U%\r,RqXqObc'P"]
    assert roads_.MAX_DISTANCE_KM == 100
    assert roads_.ROAD_FIELDS == ("id", "name", "start", "end", "distance")
    assert roads_.UPDATABLE_FIELDS == ("name", "start", "end", "distance")
    with pytest.raises(ValueError):
        roads_.delete_road(data=var_0, road_id=var_0)

#  This file was automatically generated using Pynguin.

import pytest
import sys
import traffic_app.routes

routes_ = sys.modules["traffic_app.routes"]


def test_0():
    var_0 = "Add a road and return it.\n\n    Raises ValueError if the road fails validate_road.\n    w cannot be negative.w to wDescription must be text."
    var_1 = "I[Ox}9\rk.v q5"
    routes_.explain_no_route(data={}, start=var_0, end=var_1)


@pytest.mark.xfail(strict=True)
def test_1():
    var_0 = "The new time is older than the latest record.'w' is not available yet."
    routes_.best_route(
        data={"total": 4924, "Data is missing the '": "Y*cJTE;>q)"},
        start=0.5,
        end=var_0,
    )


@pytest.mark.xfail(strict=True)
def test_2():
    routes_.score_route(data=[], road_ids=-2460.95)


def test_3():
    var_0 = abs
    with pytest.raises(ValueError):
        routes_.find_routes(data={}, start=var_0, end=var_0)


def test_4():
    var_0 = "=ZA-lh1)#FK"
    var_1 = "Road "
    with pytest.raises(ValueError):
        routes_.find_routes(data={}, start=var_0, end=var_1)


@pytest.mark.xfail(strict=True)
def test_5():
    var_0 = 'F"P/Tl0i+'
    routes_.best_route(
        data={
            "\nSmart City Traffic Management System": 2917.74,
            ", medium ": "status.Maximum age must be a number..Error: ",
            "Goodbye.": 0,
        },
        start=var_0,
        end=var_0,
    )


def test_6():
    with pytest.raises(ValueError):
        routes_.find_routes(
            data={"Goodbye.": -268, "City traffic: ": True, ". Priority: ": True},
            start=(),
            end=None,
        )


@pytest.mark.xfail(strict=True)
def test_7():
    routes_.score_route(data=[-554.41, False], road_ids={"level": -545.26})


def test_8():
    with pytest.raises(ValueError):
        routes_.score_route(
            data=complex(3103.0948566, -1322.22519),
            road_ids=b"\xdex:\xa7\xb5_\xa1\xea[nG[\xf9f\xc4\xc4\xb6",
        )


@pytest.mark.xfail(strict=True)
def test_9():
    var_0 = lambda *args, **kwargs: True
    var_1 = bool
    routes_.score_route(data=var_0, road_ids=var_1)


def test_10():
    var_0 = "Add a road and return it.\n\n    Raises ValueError if the road fails validate_road.\n    w cannot be negative.w to wDescription must be text."
    var_1 = "I[Ox}9\rk.v q5"
    routes_.explain_no_route(data={}, start=var_0, end=var_1)

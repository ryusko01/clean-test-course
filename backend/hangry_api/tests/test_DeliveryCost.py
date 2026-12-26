from types import SimpleNamespace

import pytest

from api.controllers import Delivery


@pytest.mark.parametrize(
    ("quantities", "delivery_distance", "expected_cost"),
    [
        ([5, 5, 5], 6, 7.50),
        ([2, 2, 2], 4, 5.00),
        ([1, 1, 1], 3, 3.50),
    ],
)
def test_delivery_cost(quantities, delivery_distance, expected_cost):
    order = [SimpleNamespace(quantity=quantity) for quantity in quantities]

    cost = Delivery.calculate(order, delivery_distance)

    assert cost == expected_cost

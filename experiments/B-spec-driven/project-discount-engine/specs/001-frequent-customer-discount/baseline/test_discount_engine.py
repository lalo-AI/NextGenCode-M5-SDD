import pytest

from discount_engine import calculate_total


def test_normal_purchase_without_discount():
    assert calculate_total(20, 3) == pytest.approx(60)


def test_quantity_9_has_no_discount():
    assert calculate_total(10, 9) == pytest.approx(90)


def test_quantity_10_applies_10_percent_discount():
    assert calculate_total(10, 10) == pytest.approx(90)


def test_quantity_greater_than_10_applies_10_percent_discount():
    assert calculate_total(10, 15) == pytest.approx(135)


@pytest.mark.parametrize("unit_price", [0, -5, "10", None])
def test_invalid_unit_price_raises(unit_price):
    with pytest.raises(ValueError):
        calculate_total(unit_price, 1)


def test_quantity_zero_raises():
    with pytest.raises(ValueError):
        calculate_total(10, 0)


def test_negative_quantity_raises():
    with pytest.raises(ValueError):
        calculate_total(10, -3)


@pytest.mark.parametrize("quantity", [2.5, 10.0, "10", True])
def test_non_integer_quantity_raises(quantity):
    with pytest.raises(ValueError):
        calculate_total(10, quantity)

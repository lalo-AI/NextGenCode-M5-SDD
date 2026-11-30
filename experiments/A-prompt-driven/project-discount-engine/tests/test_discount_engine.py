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


# --- Frequent customer discount ---


def test_default_is_not_frequent_customer():
    assert calculate_total(20, 3) == calculate_total(20, 3, is_frequent_customer=False)


def test_non_frequent_customer_keeps_existing_behavior():
    assert calculate_total(10, 15, is_frequent_customer=False) == pytest.approx(135)


def test_frequent_customer_gets_5_percent_discount():
    assert calculate_total(20, 3, is_frequent_customer=True) == pytest.approx(57)


def test_frequent_customer_quantity_9_only_frequent_discount():
    assert calculate_total(10, 9, is_frequent_customer=True) == pytest.approx(85.5)


def test_frequent_customer_discount_stacks_with_volume_discount():
    # 100 -> 90 (volume 10%) -> 85.5 (frequent 5%)
    assert calculate_total(10, 10, is_frequent_customer=True) == pytest.approx(85.5)


def test_frequent_customer_with_large_quantity():
    # 150 -> 135 -> 128.25
    assert calculate_total(10, 15, is_frequent_customer=True) == pytest.approx(128.25)


@pytest.mark.parametrize("flag", [1, 0, "yes", None, "True"])
def test_invalid_frequent_customer_flag_raises(flag):
    with pytest.raises(ValueError):
        calculate_total(10, 1, is_frequent_customer=flag)


def test_frequent_customer_flag_is_keyword_only():
    with pytest.raises(TypeError):
        calculate_total(10, 1, True)


def test_frequent_customer_does_not_bypass_input_validation():
    with pytest.raises(ValueError):
        calculate_total(0, 1, is_frequent_customer=True)
    with pytest.raises(ValueError):
        calculate_total(10, 0, is_frequent_customer=True)

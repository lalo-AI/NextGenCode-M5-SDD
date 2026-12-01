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


# --- Frequent customer discount (specs/001-frequent-customer-discount) ---


@pytest.mark.parametrize("previous_purchases", [-1, 5.0, "5", None, True])
def test_invalid_previous_purchases_raises(previous_purchases):
    with pytest.raises(ValueError):
        calculate_total(10, 1, previous_purchases=previous_purchases)


def test_zero_previous_purchases_is_accepted():
    assert calculate_total(20, 3, previous_purchases=0) == pytest.approx(60)


@pytest.mark.parametrize(
    "unit_price, quantity",
    [(0, 1), (10, 0), (10, 2.5)],
)
def test_existing_validations_still_apply_for_frequent_customer(unit_price, quantity):
    with pytest.raises(ValueError):
        calculate_total(unit_price, quantity, previous_purchases=5)


def test_frequent_customer_gets_5_percent_discount():
    assert calculate_total(20, 3, previous_purchases=5) == pytest.approx(57)


def test_4_previous_purchases_is_not_frequent():
    assert calculate_total(20, 3, previous_purchases=4) == pytest.approx(60)


def test_many_previous_purchases_gets_5_percent_discount():
    assert calculate_total(100, 1, previous_purchases=12) == pytest.approx(95)


def test_previous_purchases_can_be_passed_positionally():
    assert calculate_total(20, 3, 5) == pytest.approx(57)


def test_without_previous_purchases_behaves_as_before():
    assert calculate_total(20, 3) == pytest.approx(60)


def test_frequent_customer_with_volume_gets_only_the_larger_discount():
    # 10% volume wins over 5% frequent customer: not 85 (stacked) nor 85.5 (chained)
    assert calculate_total(10, 10, previous_purchases=5) == pytest.approx(90)


def test_volume_without_previous_purchases_unchanged():
    assert calculate_total(10, 10) == pytest.approx(90)


def test_frequent_customer_below_volume_threshold_gets_5_percent():
    assert calculate_total(10, 9, previous_purchases=5) == pytest.approx(85.5)


def test_large_order_from_very_frequent_customer_gets_only_volume_discount():
    assert calculate_total(10, 15, previous_purchases=20) == pytest.approx(135)

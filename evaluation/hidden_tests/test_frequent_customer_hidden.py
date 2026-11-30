import pytest


def test_not_frequent_below_threshold(calculate_total):
    assert calculate_total(100, 2, previous_purchases=4) == 200


def test_frequent_at_threshold(calculate_total):
    assert calculate_total(100, 2, previous_purchases=5) == 190


def test_frequent_above_threshold(calculate_total):
    assert calculate_total(100, 2, previous_purchases=8) == 190


def test_volume_discount_only(calculate_total):
    assert calculate_total(100, 10, previous_purchases=0) == 900


def test_discounts_do_not_stack(calculate_total):
    assert calculate_total(100, 10, previous_purchases=5) == 900


def test_zero_previous_purchases_is_valid(calculate_total):
    assert calculate_total(100, 2, previous_purchases=0) == 200


@pytest.mark.parametrize(
    "invalid_value",
    [-1, 2.5, "5", None, True],
)
def test_invalid_previous_purchases_raises(calculate_total, invalid_value):
    with pytest.raises(ValueError):
        calculate_total(100, 2, previous_purchases=invalid_value)

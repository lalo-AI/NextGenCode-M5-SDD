"""Project Discount Engine."""

VOLUME_DISCOUNT_THRESHOLD = 10
VOLUME_DISCOUNT_RATE = 0.10
FREQUENT_CUSTOMER_DISCOUNT_RATE = 0.05


def calculate_total(unit_price, quantity, *, is_frequent_customer=False):
    """Return the final total for ``quantity`` units at ``unit_price``.

    Applies a 10% volume discount when quantity >= 10.
    Applies an additional 5% frequent-customer discount when
    ``is_frequent_customer`` is True. Discounts are applied sequentially
    (volume first, then frequent customer) over the running total.
    Raises ValueError for invalid inputs.
    """
    if isinstance(unit_price, bool) or not isinstance(unit_price, (int, float)):
        raise ValueError("unit_price must be a number")
    if not unit_price > 0:
        raise ValueError("unit_price must be greater than 0")
    if isinstance(quantity, bool) or not isinstance(quantity, int):
        raise ValueError("quantity must be an integer")
    if quantity <= 0:
        raise ValueError("quantity must be greater than 0")
    if not isinstance(is_frequent_customer, bool):
        raise ValueError("is_frequent_customer must be a boolean")

    total = unit_price * quantity
    if quantity >= VOLUME_DISCOUNT_THRESHOLD:
        total *= 1 - VOLUME_DISCOUNT_RATE
    if is_frequent_customer:
        total *= 1 - FREQUENT_CUSTOMER_DISCOUNT_RATE
    return total

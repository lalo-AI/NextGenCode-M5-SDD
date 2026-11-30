"""Project Discount Engine."""

VOLUME_DISCOUNT_THRESHOLD = 10
VOLUME_DISCOUNT_RATE = 0.10


def calculate_total(unit_price, quantity):
    """Return the final total for ``quantity`` units at ``unit_price``.

    Applies a 10% volume discount when quantity >= 10.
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

    subtotal = unit_price * quantity
    if quantity >= VOLUME_DISCOUNT_THRESHOLD:
        return subtotal * (1 - VOLUME_DISCOUNT_RATE)
    return subtotal

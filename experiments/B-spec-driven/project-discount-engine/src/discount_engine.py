"""Project Discount Engine.

Calculates order totals applying the largest eligible discount: a volume
discount or a frequent customer discount (they never stack).
"""

VOLUME_DISCOUNT_THRESHOLD = 10
VOLUME_DISCOUNT_RATE = 0.10
FREQUENT_CUSTOMER_THRESHOLD = 5
FREQUENT_CUSTOMER_DISCOUNT_RATE = 0.05


def calculate_total(unit_price, quantity, previous_purchases=0):
    """Return the final total for ``quantity`` units at ``unit_price``.

    ``previous_purchases`` is the customer's number of previous purchases
    (optional, defaults to 0).

    Eligible discounts:
    - 10% volume discount when quantity >= 10.
    - 5% frequent customer discount when previous_purchases >= 5.

    Discounts never stack: only the largest eligible one is applied, once,
    to the subtotal.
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
    if isinstance(previous_purchases, bool) or not isinstance(previous_purchases, int):
        raise ValueError("previous_purchases must be an integer")
    if previous_purchases < 0:
        raise ValueError("previous_purchases must be greater than or equal to 0")

    subtotal = unit_price * quantity

    eligible_rates = []
    if quantity >= VOLUME_DISCOUNT_THRESHOLD:
        eligible_rates.append(VOLUME_DISCOUNT_RATE)
    if previous_purchases >= FREQUENT_CUSTOMER_THRESHOLD:
        eligible_rates.append(FREQUENT_CUSTOMER_DISCOUNT_RATE)

    rate = max(eligible_rates, default=0)
    if rate > 0:
        return subtotal * (1 - rate)
    return subtotal

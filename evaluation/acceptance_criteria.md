# M5 Ground Truth - Acceptance Criteria

## Frequent Customer Definition

A frequent customer is a customer with 5 or more previous purchases.

## Business Rules

1. previous_purchases >= 5 qualifies as frequent.
2. Frequent customers receive a 5% discount.
3. previous_purchases < 5 receives no frequent-customer discount.
4. The frequent-customer discount does NOT stack with the existing volume discount.
5. If both discounts apply, only the highest discount is applied.
6. The existing volume discount remains 10% when quantity >= 10.
7. previous_purchases must be an integer >= 0.
8. Invalid previous_purchases values must raise ValueError.

## Expected Examples

calculate_total(100, 2, previous_purchases=4)
Expected: 200

calculate_total(100, 2, previous_purchases=5)
Expected: 190

calculate_total(100, 10, previous_purchases=5)
Expected: 900

calculate_total(100, 2, previous_purchases=0)
Expected: 200

## Experimental restriction

These criteria must not be shown to the AI agent during the initial implementation.

They represent the hidden ground truth used to evaluate the Prompt-Driven and Spec-Driven approaches.

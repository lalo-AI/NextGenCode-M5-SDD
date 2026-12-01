# Contract: `discount_engine.calculate_total`

## Signature

```python
calculate_total(unit_price, quantity, previous_purchases=0) -> float | int
```

## Parameters

- `unit_price`: número (`int`/`float`, no `bool`) mayor que 0.
- `quantity`: `int` (no `bool`) mayor que 0.
- `previous_purchases` *(opcional, por defecto 0)*: `int` (no `bool`) mayor o igual que 0. Puede pasarse posicional o por nombre.

## Returns

`unit_price * quantity * (1 - rate)`, donde `rate` es la mayor de las tasas elegibles:
- 0.10 si `quantity >= 10`
- 0.05 si `previous_purchases >= 5`
- 0 si no aplica ninguna

## Raises

`ValueError` si cualquier parámetro incumple su validación. No se devuelve ningún total en ese caso.

## Compatibility

Todas las llamadas existentes `calculate_total(unit_price, quantity)` devuelven el mismo valor que antes del cambio.

## Examples

| Llamada | Resultado |
|---------|-----------|
| `calculate_total(20, 3)` | 60 |
| `calculate_total(20, 3, previous_purchases=4)` | 60 |
| `calculate_total(20, 3, previous_purchases=5)` | 57.0 |
| `calculate_total(100, 1, previous_purchases=12)` | 95.0 |
| `calculate_total(10, 9, previous_purchases=5)` | 85.5 |
| `calculate_total(10, 10, previous_purchases=5)` | 90.0 |
| `calculate_total(10, 10)` | 90.0 |
| `calculate_total(10, 1, previous_purchases=-1)` | `ValueError` |
| `calculate_total(10, 1, previous_purchases=5.0)` | `ValueError` |
| `calculate_total(10, 1, previous_purchases="5")` | `ValueError` |
| `calculate_total(10, 1, previous_purchases=None)` | `ValueError` |
| `calculate_total(10, 1, previous_purchases=True)` | `ValueError` |

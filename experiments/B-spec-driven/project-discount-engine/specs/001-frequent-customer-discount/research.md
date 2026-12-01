# Research: Descuento para clientes frecuentes

No quedaron `NEEDS CLARIFICATION` en el Technical Context. Las decisiones de diseño son:

## R1. Cómo recibe la función el dato del cliente

- **Decision**: Parámetro nuevo `previous_purchases: int = 0` como tercer parámetro de `calculate_total`, usable posicional o por nombre.
- **Rationale**: Mantiene intactas las llamadas existentes (FR-004); el valor por defecto 0 equivale a "no frecuente". Un entero refleja la decisión de la spec (Q1: B) y deja la regla del umbral dentro del motor.
- **Alternatives considered**: `is_frequent: bool` (descartado: la spec decidió que el motor evalúa el umbral); objeto `Customer` (descartado: abstracción innecesaria para un solo dato); `None` como valor por defecto (descartado: la spec trata un nulo explícito como entrada inválida).

## R2. Validación de `previous_purchases`

- **Decision**: Aceptar sólo `int` que no sea `bool` y que sea ≥ 0; si no, `ValueError`. Se valida junto con precio y cantidad, antes de calcular.
- **Rationale**: Misma política que ya se aplica a `quantity` (rechaza `bool`, `float`, `str`), cumpliendo FR-006 y el edge case de nulo explícito.
- **Alternatives considered**: Aceptar floats enteros como `5.0` (descartado: inconsistente con `quantity`, que rechaza `10.0`).

## R3. Regla de combinación de descuentos

- **Decision**: Reunir las tasas aplicables (`0.10` si `quantity >= 10`; `0.05` si `previous_purchases >= 5`), elegir `max` (o 0 si ninguna) y devolver `subtotal * (1 - rate)`.
- **Rationale**: Implementa FR-005 ("sólo el mayor") de forma genérica: si las tasas cambian en el futuro, la regla sigue siendo correcta sin tocar la lógica.
- **Alternatives considered**: `if/elif` con prioridad fija al volumen (descartado: codifica el resultado de comparar las tasas actuales en vez de la regla).

## R4. Redondeo

- **Decision**: Sin redondeo adicional; se devuelve el resultado en coma flotante como hoy (p. ej. 85.5, 57.0).
- **Rationale**: Supuesto de la spec; los tests existentes comparan con `pytest.approx`.
- **Alternatives considered**: `round(..., 2)` o `Decimal` (descartado: cambiaría el comportamiento existente, fuera de alcance).

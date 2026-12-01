# Data Model: Descuento para clientes frecuentes

El motor no persiste datos; las "entidades" son entradas y constantes de una función pura.

## Entradas de `calculate_total`

| Campo | Tipo | Obligatorio | Validación | Error |
|-------|------|-------------|------------|-------|
| `unit_price` | `int` o `float` (no `bool`) | Sí | `> 0` | `ValueError` (sin cambios) |
| `quantity` | `int` (no `bool`) | Sí | `> 0` | `ValueError` (sin cambios) |
| `previous_purchases` | `int` (no `bool`) | No, por defecto `0` | `>= 0` | `ValueError` **(nuevo)** |

## Constantes de descuento

| Constante | Valor | Condición de elegibilidad |
|-----------|-------|---------------------------|
| `VOLUME_DISCOUNT_THRESHOLD` / `VOLUME_DISCOUNT_RATE` | 10 / 0.10 | `quantity >= 10` (sin cambios) |
| `FREQUENT_CUSTOMER_THRESHOLD` / `FREQUENT_CUSTOMER_DISCOUNT_RATE` | 5 / 0.05 | `previous_purchases >= 5` **(nuevo)** |

## Derivados

- **subtotal** = `unit_price × quantity`
- **tasa aplicada** = máximo de las tasas elegibles, o 0 si ninguna (los descuentos nunca se acumulan)
- **total** = `subtotal × (1 − tasa aplicada)`

## Tabla de decisión

| `quantity >= 10` | `previous_purchases >= 5` | Tasa aplicada |
|------------------|---------------------------|---------------|
| No | No | 0% |
| No | Sí | 5% |
| Sí | No | 10% |
| Sí | Sí | 10% (mayor; no 15% ni cascada) |

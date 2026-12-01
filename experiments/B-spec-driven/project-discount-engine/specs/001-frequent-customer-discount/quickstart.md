# Quickstart: Validar el descuento para clientes frecuentes

## Prerequisites

- Python 3.12+ y pytest instalados.
- Ejecutar desde la raíz del proyecto (`project-discount-engine/`).

## 1. Suite completa

```bash
python -m pytest -q
```

**Expected**: todos los tests pasan, incluidos los existentes sin modificar (prueba FR-004 / FR-007 / SC-001).

## 2. Comprobación manual de los escenarios de la spec

```bash
PYTHONPATH=src python -c "
from discount_engine import calculate_total as t
print(t(20, 3, previous_purchases=5))   # 57.0  (US1-1)
print(t(20, 3, previous_purchases=4))   # 60    (US1-2)
print(t(100, 1, previous_purchases=12)) # 95.0  (US1-3)
print(t(20, 3))                         # 60    (US1-4, compatibilidad)
print(t(10, 10, previous_purchases=5))  # 90.0  (US2-1, sólo el mayor)
print(t(10, 10))                        # 90.0  (US2-2)
print(t(10, 9, previous_purchases=5))   # 85.5  (US2-3)
"
```

## 3. Entradas inválidas

Cada una debe lanzar `ValueError` (FR-006): `previous_purchases` = `-1`, `5.0`, `"5"`, `None`, `True`.

Ver la tabla completa de ejemplos en [contracts/calculate_total.md](./contracts/calculate_total.md) y la tabla de decisión en [data-model.md](./data-model.md).

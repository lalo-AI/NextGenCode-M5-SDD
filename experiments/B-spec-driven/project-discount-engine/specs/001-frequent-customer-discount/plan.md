# Implementation Plan: Descuento para clientes frecuentes

**Branch**: `001-frequent-customer-discount` | **Date**: 2026-11-30 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `specs/001-frequent-customer-discount/spec.md`

## Summary

Agregar al motor de descuentos un descuento del 5% para clientes frecuentes (5 o más compras previas). `calculate_total` recibe un parámetro opcional nuevo, `previous_purchases` (entero ≥ 0, por defecto 0). Los descuentos no se acumulan: se calcula la tasa de cada descuento aplicable (volumen 10%, cliente frecuente 5%) y se aplica sólo la mayor, una única vez, sobre el subtotal. Las llamadas existentes de dos argumentos dan exactamente el mismo resultado que hoy.

## Technical Context

**Language/Version**: Python ≥ 3.12 (según `pyproject.toml`)

**Primary Dependencies**: Ninguna (sólo biblioteca estándar)

**Storage**: N/A (función pura; el historial lo aporta quien llama)

**Testing**: pytest (`pythonpath = ["src"]`, `testpaths = ["tests"]`)

**Target Platform**: Cualquier plataforma con Python 3.12+

**Project Type**: Biblioteca (un único módulo, `src/discount_engine.py`)

**Performance Goals**: N/A (cálculo O(1))

**Constraints**: Compatibilidad hacia atrás total con `calculate_total(unit_price, quantity)`; mismas validaciones y mismo tipo de error (`ValueError`) que hoy

**Scale/Scope**: Un módulo, una función pública, ~15 líneas de cambio

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

`.specify/memory/constitution.md` es todavía la plantilla sin completar: no define principios ni gates. No hay violaciones que evaluar. Se aplican como buenas prácticas implícitas las convenciones ya presentes en el código:

| Gate implícito | Estado |
|----------------|--------|
| Compatibilidad hacia atrás de la API pública | ✅ Parámetro nuevo opcional con valor por defecto |
| Validación estricta de entradas con `ValueError` (sin aceptar `bool`) | ✅ Misma política aplicada a `previous_purchases` |
| Tests para cada regla y límite | ✅ Previstos en quickstart / tasks |
| Simplicidad (sin dependencias ni abstracciones nuevas) | ✅ Constantes de módulo + una función |

**Post-design re-check**: ✅ Sin cambios; el diseño de Phase 1 no introduce dependencias, almacenamiento ni nuevas abstracciones.

## Project Structure

### Documentation (this feature)

```text
specs/001-frequent-customer-discount/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/
│   └── calculate_total.md
└── tasks.md             # Phase 2 output (/speckit-tasks - NOT created here)
```

### Source Code (repository root)

```text
src/
└── discount_engine.py        # calculate_total + constantes de descuento

tests/
└── test_discount_engine.py   # tests existentes + nuevos tests de cliente frecuente
```

**Structure Decision**: Proyecto único existente. Se modifica `src/discount_engine.py` (nuevas constantes `FREQUENT_CUSTOMER_THRESHOLD = 5`, `FREQUENT_CUSTOMER_DISCOUNT_RATE = 0.05`, parámetro `previous_purchases`) y se amplía `tests/test_discount_engine.py`. No se crean módulos nuevos.

## Complexity Tracking

Sin violaciones; no aplica.

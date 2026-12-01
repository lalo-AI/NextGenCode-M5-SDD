---

description: "Task list for the frequent customer discount feature"
---

# Tasks: Descuento para clientes frecuentes

**Input**: Design documents from `specs/001-frequent-customer-discount/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/calculate_total.md, quickstart.md

**Tests**: Incluidos. El plan y el quickstart exigen tests para cada regla y límite, y la spec define escenarios de aceptación con valores numéricos concretos. Se sigue el orden test → implementación: los tests de Phase 2 y de US1 deben fallar antes de implementar. Los de US2 (T009) son tests de regresión que se espera que pasen al escribirse, porque T007 ya implementa la selección del descuento mayor.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2)
- Paths: single project, `src/` and `tests/` at the project root

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Confirmar la línea base antes de cambiar nada

- [X] T001 Run `python -m pytest -q` from the project root and confirm all existing tests in tests/test_discount_engine.py pass (baseline for FR-004 / FR-007 / SC-001); then copy tests/test_discount_engine.py to specs/001-frequent-customer-discount/baseline/test_discount_engine.py as the unmodified reference for T014 (the project is not tracked by git, so `git diff` cannot be used)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Nuevo parámetro opcional y su validación, que ambas historias necesitan

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T002 [P] Add failing validation tests in tests/test_discount_engine.py: a parametrized test asserting `ValueError` for `previous_purchases` in `[-1, 5.0, "5", None, True]` (per data-model.md `calculate_total.previous_purchases`; examples in contracts/calculate_total.md), a test that `previous_purchases=0` is accepted and `calculate_total(20, 3, previous_purchases=0) == pytest.approx(60)`, and a parametrized test that existing validations still apply for a frequent customer: `calculate_total(0, 1, previous_purchases=5)`, `calculate_total(10, 0, previous_purchases=5)` and `calculate_total(10, 2.5, previous_purchases=5)` raise `ValueError` (spec edge case: being a frequent customer relaxes no validation)
- [X] T003 [P] Add `FREQUENT_CUSTOMER_THRESHOLD = 5` and `FREQUENT_CUSTOMER_DISCOUNT_RATE = 0.05` module constants next to the existing volume constants in src/discount_engine.py (values per data-model.md "Constantes de descuento")
- [X] T004 Add the optional parameter `previous_purchases=0` as third parameter of `calculate_total` in src/discount_engine.py and validate it after `quantity`, raising `ValueError` on failure, per data-model.md `calculate_total.previous_purchases` (reuse the same bool-exclusion check pattern used for `quantity`, research.md R2); keep the validations of data-model.md `calculate_total.unit_price` and data-model.md `calculate_total.quantity` exactly as they are, and run them before the `previous_purchases` check; update the docstring per contracts/calculate_total.md
- [X] T005 Run `python -m pytest -q` over tests/test_discount_engine.py and confirm T002 tests and all pre-existing tests pass

**Checkpoint**: Signature extended and validated; behavior of existing calls unchanged

---

## Phase 3: User Story 1 - Cliente frecuente recibe descuento en su compra (Priority: P1) 🎯 MVP

**Goal**: Un cliente con 5 o más compras previas recibe un 5% de descuento; uno con menos, o sin dato, paga lo mismo que hoy

**Independent Test**: `calculate_total(20, 3, previous_purchases=5) == 57`, `calculate_total(20, 3, previous_purchases=4) == 60`, `calculate_total(20, 3) == 60`

### Tests for User Story 1 ⚠️

> Write these tests FIRST and ensure they FAIL before implementation

- [X] T006 [P] [US1] Add tests in tests/test_discount_engine.py for spec US1 scenarios: 5 previous purchases on 3 × 20 → 57; 4 previous purchases → 60 (threshold is inclusive at 5); 12 previous purchases on 1 × 100 → 95; positional call `calculate_total(20, 3, 5)` → 57; call without `previous_purchases` → 60. Use `pytest.approx`

### Implementation for User Story 1

- [X] T007 [US1] In src/discount_engine.py replace the volume-only `if` with rate selection per research.md R3: collect eligible rates (`VOLUME_DISCOUNT_RATE` if `quantity >= VOLUME_DISCOUNT_THRESHOLD`; `FREQUENT_CUSTOMER_DISCOUNT_RATE` if `previous_purchases >= FREQUENT_CUSTOMER_THRESHOLD`), take `max(..., default=0)`, and return `subtotal * (1 - rate)` only when `rate > 0`, otherwise return `subtotal` unchanged (preserves exact current results, e.g. `60` as int)
- [X] T008 [US1] Run `python -m pytest -q` over tests/test_discount_engine.py and confirm T006 and all earlier tests pass

**Checkpoint**: MVP delivered — frequent customers get 5% on orders below the volume threshold

---

## Phase 4: User Story 2 - Combinación con el descuento por volumen (Priority: P2)

**Goal**: Cuando aplican ambos descuentos sólo se aplica el mayor (10% por volumen), nunca acumulados ni en cascada

**Independent Test**: `calculate_total(10, 10, previous_purchases=5) == 90`, `calculate_total(10, 9, previous_purchases=5) == 85.5`

### Tests for User Story 2 ⚠️

> Regression tests: expected to PASS when written, since T007 already selects the larger rate. A failure here means T007 is wrong.

- [X] T009 [P] [US2] Add regression tests in tests/test_discount_engine.py for spec US2 scenarios and the data-model.md decision table: 10 × 10 with 5 previous purchases → 90 (not 85 nor 85.5); 10 × 10 without previous purchases → 90; 9 × 10 with 5 previous purchases → 85.5; 15 × 10 with 20 previous purchases → 135. Use `pytest.approx`

### Implementation for User Story 2

- [X] T010 [US2] Run the T009 tests against src/discount_engine.py; if any fails, fix the rate selection from T007 so that only the larger eligible rate is applied once (no stacking, no chained application). No code change is expected
- [X] T011 [US2] Run `python -m pytest -q` over tests/test_discount_engine.py and confirm all tests pass

**Checkpoint**: Both stories work; combination rule (FR-005) verified

---

## Phase 5: Polish & Cross-Cutting Concerns

- [X] T012 [P] Update the module docstring and the `description` in pyproject.toml to mention the frequent customer discount alongside the volume discount
- [X] T013 Run the manual checks in specs/001-frequent-customer-discount/quickstart.md (sections 2 and 3) and confirm the printed values match the expected ones
- [X] T014 Run `diff specs/001-frequent-customer-discount/baseline/test_discount_engine.py tests/test_discount_engine.py` and confirm it shows only added lines (no `<` lines), proving no pre-existing test was modified (SC-001)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: no dependencies
- **Foundational (Phase 2)**: depends on Setup; blocks both user stories
- **US1 (Phase 3)**: depends on Foundational
- **US2 (Phase 4)**: depends on Foundational; its implementation reuses the rate selection from T007, so in practice run after US1 (its tests, T009, can be written in parallel with US1)
- **Polish (Phase 5)**: depends on US1 and US2

### Within Each Story

- Tests written first and seen failing → implementation → full test run (except US2's regression tests, expected to pass on first run)

### Parallel Opportunities

- T002 (tests file) ∥ T003 (source file)
- T006 ∥ T009 if written by different people, since both only add tests (same file: coordinate merges)
- T012 ∥ T013

---

## Parallel Example: Foundational

```bash
Task: "T002 Add failing validation tests for previous_purchases in tests/test_discount_engine.py"
Task: "T003 Add frequent customer constants in src/discount_engine.py"
```

## Parallel Example: User Story 1

```bash
Task: "T006 [US1] Add US1 acceptance tests in tests/test_discount_engine.py"
# T007 follows once T006 is failing as expected
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Phase 1 → Phase 2 → Phase 3
2. **STOP and VALIDATE**: frequent customers get 5% on small orders, existing totals unchanged
3. Since T007 already implements `max` selection, the MVP is also correct for large orders

### Incremental Delivery

1. Setup + Foundational → validated signature
2. US1 → MVP
3. US2 → explicit proof of the "only the larger discount" rule
4. Polish → docs and final validation

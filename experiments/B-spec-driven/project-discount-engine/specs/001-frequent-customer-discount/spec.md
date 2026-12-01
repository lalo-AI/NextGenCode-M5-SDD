# Feature Specification: Descuento para clientes frecuentes

**Feature Branch**: `001-frequent-customer-discount`

**Created**: 2026-11-30

**Status**: Draft

**Input**: User description: "Agrega un descuento para clientes frecuentes."

## Clarifications

### Session 2026-11-30

- Q: ¿Cómo se determina si un cliente es frecuente? → A: Quien llama indica el número de compras previas del cliente; es frecuente si tiene 5 o más.
- Q: ¿Qué porcentaje de descuento recibe un cliente frecuente? → A: 5% sobre el subtotal.
- Q: ¿Cómo se combina con el descuento por volumen? → A: Los descuentos no se acumulan; sólo se aplica el mayor de los aplicables.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Cliente frecuente recibe descuento en su compra (Priority: P1)

Al calcular el total de un pedido se puede indicar cuántas compras previas tiene el cliente. Si tiene 5 o más, es cliente frecuente y el total refleja un descuento del 5% por fidelidad. Un cliente no frecuente paga exactamente lo mismo que hoy.

**Why this priority**: Es el núcleo de la funcionalidad solicitada: premiar la recurrencia del cliente con un precio menor. Sin esto no hay feature.

**Independent Test**: Calcular el total de un pedido pequeño (sin descuento por volumen) para un cliente frecuente y para uno no frecuente, y comprobar que sólo el primero recibe el descuento de fidelidad.

**Acceptance Scenarios**:

1. **Given** un cliente con 5 compras previas y un pedido de 3 unidades a 20 (subtotal 60, sin descuento por volumen), **When** se calcula el total, **Then** el total es 57 (5% de descuento).
2. **Given** un cliente con 4 compras previas y el mismo pedido, **When** se calcula el total, **Then** el total es 60 (sin descuento).
3. **Given** un cliente con 12 compras previas y un pedido de 1 unidad a 100, **When** se calcula el total, **Then** el total es 95.
4. **Given** un cálculo de total en el que no se indica información del cliente, **When** se calcula el total, **Then** el resultado es idéntico al comportamiento actual (el cliente se trata como no frecuente).

---

### User Story 2 - Combinación con el descuento por volumen (Priority: P2)

Un cliente frecuente que además compra 10 o más unidades califica a la vez para el descuento por volumen existente (10%) y para el descuento por cliente frecuente (5%). Los descuentos no se acumulan: sólo se aplica el mayor, por lo que en ese caso se aplica únicamente el 10% por volumen.

**Why this priority**: Los clientes frecuentes son justamente los más propensos a hacer pedidos grandes; sin una regla explícita el resultado sería ambiguo, pero la funcionalidad básica (P1) aporta valor sin ella.

**Independent Test**: Calcular el total de un pedido de 10 unidades a 10 para un cliente frecuente y comprobar que el resultado coincide con la regla de combinación definida.

**Acceptance Scenarios**:

1. **Given** un cliente frecuente y un pedido de 10 unidades a 10 (subtotal 100), **When** se calcula el total, **Then** el total es 90 (sólo se aplica el descuento mayor, el 10% por volumen; no 85 ni 85,5).
2. **Given** un cliente no frecuente y un pedido de 10 unidades a 10, **When** se calcula el total, **Then** el total es 90 (sólo descuento por volumen, como hoy).
3. **Given** un cliente frecuente y un pedido de 9 unidades a 10, **When** se calcula el total, **Then** el total es 85,5 (sólo 5% por cliente frecuente sobre 90).

---

### Edge Cases

- ¿Qué pasa si el número de compras previas es inválido (negativo, decimal, texto, nulo explícito o un valor verdadero/falso)? → Se rechaza el cálculo con un error de entrada inválida, igual que con precio o cantidad inválidos.
- ¿Qué pasa con 0 compras previas? → Es válido; el cliente no es frecuente.
- ¿Qué pasa si el precio unitario o la cantidad son inválidos para un cliente frecuente? → Se mantienen exactamente las mismas validaciones y errores actuales; ser cliente frecuente no relaja ninguna validación.
- ¿Qué pasa en el umbral exacto? → El umbral es inclusivo: 4 compras previas no califican, 5 sí.
- ¿Puede el total resultante ser negativo o cero? → No; con precio y cantidad válidos el total siempre es mayor que 0.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: El cálculo del total MUST aceptar, de forma opcional, el número de compras previas del cliente. Si no se indica, se toma como 0.
- **FR-002**: Un cliente MUST considerarse frecuente si y sólo si su número de compras previas es 5 o más (umbral inclusivo).
- **FR-003**: Para un cliente frecuente, el sistema MUST aplicar un descuento del 5% sobre el subtotal.
- **FR-004**: Cuando no se proporcione el número de compras previas, el sistema MUST comportarse exactamente igual que hoy (cliente no frecuente), garantizando compatibilidad total con los cálculos existentes.
- **FR-005**: Los descuentos MUST NOT acumularse: cuando un pedido califique para más de un descuento, el sistema MUST aplicar sólo el de mayor porcentaje (con las tasas actuales, el 10% por volumen prevalece sobre el 5% por cliente frecuente).
- **FR-006**: El sistema MUST rechazar con un error de entrada inválida un número de compras previas que no sea un entero mayor o igual a 0 (incluidos decimales, texto, nulo explícito y valores verdadero/falso), sin calcular un total.
- **FR-007**: Las reglas existentes (descuento por volumen del 10% a partir de 10 unidades y validaciones de precio y cantidad) MUST permanecer sin cambios.

### Key Entities *(include if feature involves data)*

- **Pedido**: precio unitario y cantidad; produce un subtotal (precio × cantidad).
- **Compras previas del cliente**: número entero ≥ 0, opcional (por defecto 0), que determina si el cliente es frecuente (≥ 5).
- **Descuento**: reducción porcentual aplicada al subtotal; existen dos tipos (por volumen 10% y por cliente frecuente 5%) y nunca se acumulan: se aplica sólo el mayor.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: El 100% de los cálculos existentes (sin información de cliente) producen exactamente el mismo total que antes del cambio.
- **SC-002**: El 100% de los pedidos de clientes con 5 o más compras previas y menos de 10 unidades reciben exactamente un 5% de descuento, y ningún pedido recibe más de un descuento a la vez.
- **SC-003**: El 100% de las entradas inválidas de información de cliente producen un error explícito y ninguna produce un total.
- **SC-004**: Cualquier persona del negocio puede predecir el total de un pedido a mano, con las reglas de esta especificación, sin ambigüedad.

## Assumptions

- El sistema no almacena historial de clientes: el número de compras previas lo proporciona quien solicita el cálculo.
- El descuento por cliente frecuente es un porcentaje fijo, no un monto fijo, y se aplica sobre el subtotal del pedido.
- Programas de fidelidad por niveles (bronce/plata/oro), puntos o cupones quedan fuera de alcance.
- No se aplica redondeo adicional más allá del que ya realiza el cálculo actual.
- El umbral de cantidad (10 unidades) y la tasa (10%) del descuento por volumen no cambian.

# 3. Fase C · Selección FEFO y regla de reposición

## 3.1 FEFO (First-Expired, First-Out)

**Entrada:** L lotes (código, SKU, vencimiento, disponible), el SKU pedido, la cantidad *q* > 0, la fecha de hoy y una política ∈ {parcial, rechazar}.
**Salida:** un plan [(lote, cantidad)], la cantidad pendiente y un estado ∈ {COMPLETO, PARCIAL, RECHAZADO}.

```
RESERVAR_FEFO(lotes, sku, q, hoy, política)
  validar q entero > 0 ; validar cada lote (código, fecha, disponible ≥ 0)
  candidatos ← [l ∈ lotes | l.sku = sku ∧ l.vencimiento ≥ hoy ∧ l.disponible > 0]
  ordenar candidatos por (vencimiento ascendente, código ascendente)   // desempate reproducible
  plan ← [] ; pendiente ← q
  para cada l en candidatos:
      si pendiente = 0: salir
      tomar ← mín(pendiente, l.disponible)
      plan.agregar((l.código, tomar)) ; pendiente ← pendiente − tomar
  si pendiente = 0: devolver (plan, 0, COMPLETO)
  si política = rechazar: devolver ([], q, RECHAZADO)
  devolver (plan, pendiente, PARCIAL)          // lo pendiente espera reposición
```

- **Restricciones operativas:** se excluyen los lotes vencidos (vencimiento < hoy) y los que tienen disponible = 0. Un lote que **vence hoy** sigue siendo elegible (caso límite probado). Si dos lotes vencen el mismo día, gana el **código menor**, lo que da un resultado determinista y auditable.
- **Política si no alcanza:** *parcial* reserva lo posible y deja el pendiente para que la regla de reposición lo cubra. *rechazar* no reserva nada, para no bloquear stock en un pedido que no puede salir. Una tercera opción, *esperar reposición*, equivale a *rechazar ahora y reintentar* cuando entre la OC.
- **Terminación:** el bucle recorre una lista finita, avanza un lote por iteración y se detiene antes si *pendiente* llega a 0. Como *pendiente* es un entero no negativo que solo decrece, el algoritmo termina.
- **Complejidad:** filtrar O(L) + ordenar O(L log L) + recorrer O(L), en total **O(L log L) de tiempo y O(L) de espacio**. Si los lotes ya llegan ordenados (por ejemplo, con un índice por SKU y fecha en la base de datos), el recorrido cuesta O(L).

**Ejemplo** (`data/lotes.json`, hoy = 2026-11-26, LECHE-1L, se piden 25): L-0105 se excluye por vencido y L-0120 por no tener stock. L-0110 y L-0112 vencen ambos el 28-nov y gana L-0110 por código. El plan queda: L-0110 × 8, L-0112 × 12, L-0131 × 5 → COMPLETO. Si se piden 60: con *parcial* se reservan 50 y quedan 10 pendientes; con *rechazar* no se reserva nada.

## 3.2 Regla de reposición (punto de pedido)

```
SUGERIR_REPOSICIÓN(skus)
  vistos ← ∅ ; salida ← []
  para cada s en skus:
      validar campos enteros ≥ 0 y objetivo ≥ mínimo ; si s.código ∈ vistos: error
      posición ← s.disponible + s.en_orden + s.sugerido_pendiente − s.reservado
      si posición ≤ s.mínimo: sugerencia ← máx(0, s.objetivo − posición)
      si no:                  sugerencia ← 0
      salida.agregar((s.código, posición, sugerencia))
  devolver salida
```

- **Cómo se evitan sugerencias duplicadas:** (1) *en_orden* suma las cantidades de las **órdenes de compra abiertas** (estados Aprobada, Enviada y RecepciónParcial del autómata de la Fase A). Si ya hay una OC en camino, la posición sube y no se vuelve a sugerir. (2) *sugerido_pendiente* suma las sugerencias emitidas que todavía no se convirtieron en OC. Así, correr el proceso dos veces seguidas no duplica el pedido (es **idempotente**, y está probado en `test_reposicion_no_duplica`). (3) Un SKU repetido en la misma corrida se rechaza como dato inválido.
- **Terminación:** un solo recorrido sobre P SKUs, con trabajo O(1) por SKU.
- **Complejidad:** **O(P) de tiempo**. El espacio adicional es O(1) por SKU si se procesa en flujo, y la salida ocupa O(P) si se guardan todas las sugerencias.

| SKU | disp. | en orden | sug. pend. | reserv. | mín. | obj. | posición | sugerencia |
|---|---|---|---|---|---|---|---|---|
| LECHE-1L (enunciado) | 18 | 10 | 0 | 5 | 30 | 50 | 23 | **27** |
| YOGURT-200 | 60 | 0 | 0 | 10 | 20 | 80 | 50 | 0 |
| QUESO-500 (límite: posición = mínimo) | 5 | 0 | 0 | 5 | 0 | 25 | 0 | 25 |
| MANTEQ-250 (ya sugerido) | 10 | 0 | 32 | 2 | 15 | 40 | 40 | 0 |

Pruebas: `tests/test_inventario.py`, con casos normales, límites (vence hoy, posición = mínimo), parciales y rechazos, duplicados y datos inválidos (cantidades negativas, no enteras o de texto, objetivo < mínimo).

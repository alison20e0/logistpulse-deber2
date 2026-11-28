# Sprint 2 · Dijkstra, FEFO y reposición (26 de noviembre de 2026)

**Objetivo:** implementar Dijkstra, el pseudocódigo FEFO y la regla de reposición, con análisis de terminación y Big-O.
**Historias:** H06–H09 · **Tag:** `sprint-2`

## Revisión (demo)
- Dijkstra con predecesores múltiples: se detectó que la ruta de la Figura 5 (11 m) **empata** con R→B→A→E→D.
- FEFO con desempate por código, exclusión de lotes vencidos o vacíos y políticas *parcial*/*rechazar*.
- Reposición idempotente (OC abiertas y sugerencias pendientes cuentan en la posición).
- Pruebas normales, de límite e inválidas en `tests/test_grafo.py` y `tests/test_inventario.py`.
- Revisión por pares de las cotas Big-O: Renata Novoa (revisó el trabajo de Alison Estrella).

## Retrospectiva 
| Qué funcionó | Qué mejorar | Acción para el sprint 3 |
|---|---|---|
| Descubrimos que la ruta de la figura (11 m) no es única, porque otra ruta empata. Por eso fijamos un criterio de desempate. También entendimos por qué se usa Dijkstra y no BFS. | Tardamos en decidir qué hacer con los lotes que vencen el mismo día (se resolvió desempatando por código). | Revisar los casos límite (empates, vencidos, cantidades en cero) desde el inicio del sprint. |

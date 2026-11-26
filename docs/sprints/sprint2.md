# Sprint 2 · Dijkstra, FEFO y reposición (semana 2)

**Objetivo:** implementar Dijkstra, el pseudocódigo FEFO y la regla de reposición, con análisis de terminación y Big-O.
**Historias:** H06–H09 · **Tag:** `sprint-2`

## Revisión (demo)
- Dijkstra con predecesores múltiples: se detectó que la ruta de la Figura 5 (11 m) **empata** con R→B→A→E→D.
- FEFO con desempate por código, exclusión de lotes vencidos o vacíos y políticas *parcial*/*rechazar*.
- Reposición idempotente (OC abiertas y sugerencias pendientes cuentan en la posición).
- Pruebas normales, de límite e inválidas en `tests/test_grafo.py` y `tests/test_inventario.py`.
- Revisión por pares de las cotas Big-O: (completar con el nombre del revisor).

## Retrospectiva (completar en equipo)
| Qué funcionó | Qué mejorar | Acción para el sprint 3 |
|---|---|---|
| Escribir primero las pruebas del ejemplo del enunciado (posición 23 → 27) | | |

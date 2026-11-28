# Sprint 1 · Autómatas y grafo de planta (25 de noviembre de 2026)

**Objetivo:** modelar pedido, reserva y orden de compra como AFD; definir el grafo de planta y sus casos de ruta.
**Historias:** H01–H05 · **Tag:** `sprint-1`

## Revisión (demo)
- Tres AFD con Q, Σ, q₀, F y δ; 28 secuencias de prueba (12 válidas y 16 inválidas) con el resultado esperado.
- Archivos `.jff` generados desde el modelo Python, para que JFLAP y el código coincidan.
- Grafo no dirigido de 7 zonas y 11 pasillos, con escenarios de bloqueo E1–E5.
- Decisión registrada: *Cancelado* forma parte de F en el pedido (justificación en `docs/01_automatas.md` §1.1).

## Retrospectiva 
| Qué funcionó | Qué mejorar | Acción para el sprint 2 |
|---|---|---|
| Usar símbolos de una letra facilitó probar en JFLAP | Discutimos tarde qué estados son finales | Acordar los criterios de modelado antes de dibujar |
| Los tres autómatas (pedido, reserva y orden de compra) quedaron modelados y las 28 secuencias de prueba dan el resultado esperado. | Dejamos las capturas de JFLAP para el final, y por eso el sprint no se pudo cerrar del todo. | Probar en JFLAP y guardar las capturas antes de dar un sprint por terminado. |
| La documentación estaba bien organizada y los criterios de revisión eran claros | Coordinar con mayor anticipación las revisiones cruzadas para no dejar cambios al final | Revisar los avances de cada sprint con al menos un día de margen antes del cierre |

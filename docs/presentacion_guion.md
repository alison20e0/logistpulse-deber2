# Guion de la presentación (8–10 minutos)

| Min | Tema | Contenido y apoyo visual | Quién |
|---|---|---|---|
| 0:00–1:00 | Contexto | LOGISTPULSE: pedidos, reservas, compras, planta, AMR. Pregunta guía: ¿qué se puede resolver y a qué costo? | Alison Estrella |
| 1:00–3:00 | Autómatas | `automata_pedido.png`: Q, Σ, δ, F. Demo en JFLAP con `crpedt` (acepta) y `d` (rechaza: δ(Borrador, d) indefinida). Explicar por qué Cancelado ∈ F. Reserva `vp` rechazada y OC `sre` rechazada | Renata Novoa |
| 3:00–4:30 | Ruta de la planta | `planta_ruta.png`. Dijkstra con pesos ≥ 0, O((V+E) log V). Hallazgo: **dos rutas de 11 m empatadas**; con el pasillo A–E bloqueado queda la de la figura; con E bloqueada no hay ruta | Alison Estrella |
| 4:30–6:00 | FEFO y reposición | Ejemplo de lotes (desempate L-0110 < L-0112, el vencido se excluye). Reposición 18+10−5 = 23 ≤ 30 → 27. Cómo se evitan duplicados. O(L log L) y O(P) | Renata Novoa |
| 6:00–8:00 | Un caso de complejidad | C2 TSP: verificador O(n) frente a búsqueda O(n!). Reducción HAM-CYCLE ≤p TSP (pesos 1/2, L = n). Heurística 33 vs. óptimo 26: la heurística no puede decir "No". Tabla resumen de los 10 | Alison Estrella |
| 8:00–9:30 | Límites | "Decidible ≠ rápido" (59! recorridos) frente al problema de la parada (no hay cota). Conclusiones | Renata Novoa |
| 9:30–10:00 | Preguntas | | Todos |

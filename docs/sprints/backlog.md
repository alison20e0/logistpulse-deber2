# Backlog del producto · Deber 2 LOGISTPULSE

> Reemplacen `Integrante 1..4` por los nombres reales. Los roles **rotan** en cada sprint (Coordinación, Formalización, Algoritmos y análisis, Implementación y validación).

| ID | Historia / unidad de trabajo | Sprint | Responsable | Evidencia (archivo) | Estado |
|---|---|---|---|---|---|
| H01 | Como planificador quiero el AFD del pedido para rechazar despachos sin confirmar | 1 | Integrante 1 | `jflap/pedido.jff`, `docs/01_automatas.md` | Hecho |
| H02 | AFD de la reserva (no consumir sin confirmar) | 1 | Integrante 2 | `jflap/reserva.jff` | Hecho |
| H03 | AFD de la orden de compra (rechazada no se emite) | 1 | Integrante 3 | `jflap/orden_compra.jff` | Hecho |
| H04 | Secuencias válidas e inválidas (≥ 2 + 2 por autómata) y capturas de JFLAP | 1 | Integrante 4 | `jflap/pruebas_*.txt`, `diagramas/capturas_jflap/` | Hecho (faltan capturas) |
| H05 | Grafo de la planta: vértices, aristas, pesos, bloqueos, origen y destino | 1 | Integrante 1 | `data/planta.json`, `docs/02_grafo_rutas.md` | Hecho |
| H06 | Dijkstra con predecesores, empates y bloqueos | 2 | Integrante 2 | `logistpulse/grafo.py`, `tests/test_grafo.py` | Hecho |
| H07 | Pseudocódigo FEFO + desempate + política de faltante | 2 | Integrante 3 | `logistpulse/inventario.py`, `docs/03_fefo_reposicion.md` | Hecho |
| H08 | Regla de reposición sin sugerencias duplicadas | 2 | Integrante 4 | `tests/test_inventario.py` | Hecho |
| H09 | Análisis de terminación y Big-O (rutas, FEFO, reposición) revisado por pares | 2 | Integrante 1 | `docs/02*`, `docs/03*` | Hecho |
| H10–H12 | Correos P1, P2, P3 (ficha + código + pruebas) | 3 | Integrante 2 | `logistpulse/casos/grupo_p.py` | Hecho |
| H13–H16 | Correos N1–N4 (certificado + verificador) | 3 | Integrante 3 | `logistpulse/casos/grupo_np.py` | Hecho |
| H17–H19 | Correos C1–C3 (verificador + reducción + exacto vs. heurística) | 3 | Integrante 4 | `logistpulse/casos/grupo_npc.py` | Hecho |
| H20 | Tabla resumen de los 10 casos y respuestas en el simulador | 3 | Integrante 1 | `docs/04_fichas_correos.md`, `docs/informe_simulador.txt` | Pendiente: exportar desde el simulador |
| H21 | Nota sobre la parada y decidibilidad vs. eficiencia | 3 | Integrante 2 | `docs/05_decidibilidad_parada.md` | Hecho |
| H22 | Informe PDF, release v1.0 y presentación de 8–10 min | 3 | Todos | `entrega/`, tag `v1.0` | Hecho |

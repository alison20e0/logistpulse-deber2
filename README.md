# LOGISTPULSE · Deber 2 de Teoría de la Computación (USFQ)

Decisiones, algoritmos y límites computacionales: autómatas de pedidos, reservas y compras; ruta del AMR con Dijkstra; FEFO y reposición; y el análisis P / NP / NP-completo de los 10 correos del simulador.

**Equipo:** Integrante 1 · Integrante 2 · Integrante 3 · Integrante 4 *(reemplazar por los nombres)*

## Ejecutar

```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m pytest -v                  # 128 pruebas: normales, límite e inválidas
python scripts/ejecutar_todo.py      # reproduce todas las salidas -> docs/salidas_observadas.txt
python scripts/generar_jflap.py      # regenera jflap/*.jff desde el modelo
python scripts/generar_diagramas.py  # regenera diagramas/*.png (requiere Graphviz)
```

Solo usa la biblioteca estándar de Python 3.10+ (pytest para las pruebas).

## Estructura

| Carpeta / archivo | Contenido | Fase |
|---|---|---|
| `logistpulse/automatas.py`, `jflap/*.jff`, `jflap/pruebas_*.txt` | AFD de pedido, reserva y orden de compra, con sus secuencias | A |
| `data/planta.json`, `logistpulse/grafo.py` | Grafo de la planta, Dijkstra, BFS y bloqueos | B |
| `data/lotes.json`, `data/skus.json`, `logistpulse/inventario.py` | FEFO y reposición | C |
| `logistpulse/casos/grupo_p.py`, `grupo_np.py`, `grupo_npc.py` | Los 10 correos: búsqueda, verificador, reducciones y heurísticas | D, E |
| `simulador/*.py` | Versiones autocontenidas para pegar en el formulario de cada correo | D |
| `tests/` | pytest | E |
| `docs/01…05_*.md` | Informe por secciones (autómatas, rutas, FEFO, fichas, parada) | A–F |
| `docs/06_respuestas_simulador.md` | Qué marcar en cada correo del simulador | D |
| `docs/sprints/` | Backlog, revisión y retrospectiva de los 3 sprints | Gestión |
| `docs/presentacion_guion.md` | Guion de la exposición de 8–10 min | Comunicación |
| `diagramas/` | Diagramas de estados y grafo con la ruta (PNG/SVG/DOT) | A, B |
| `entrega/` | Informe en PDF y DOCX | Entrega |

## Resultados clave

- **Autómatas:** 28/28 secuencias con el veredicto esperado, tanto en el modelo Python como en los `.jff`.
- **Ruta del AMR R→D:** 11 m. La ruta de la figura (R→B→A→P→E→D) **empata** con R→B→A→E→D.
- **FEFO:** el desempate por código es reproducible. **Reposición:** el ejemplo del enunciado da posición 23 y sugerencia **27**.
- **Correos:** P1 Sí · P2 8 h · P3 10 camiones/día · N1 Sí · N2 d = 7 · N3 x = 6 · N4 [0,2,1] · C1 satisfacible · C2 15 km ≤ 20 · C3 {B}.

## Historial y versiones

Hay un commit por historia, agrupados por sprint, con los tags `sprint-1`, `sprint-2`, `sprint-3` y el release `v1.0`. Consultar con `git log --oneline --decorate`.

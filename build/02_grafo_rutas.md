# 2. Fase B · La planta como grafo ponderado y la ruta del AMR

## 2.1 Modelo

- **Vértices V** (|V| = 7): R Recepción, A Pasillo A, B Pasillo B, C Pasillo C, P Picking, E Empaque, D Despacho.
- **Aristas E** (|E| = 11), **no dirigidas**, porque los pasillos se recorren en ambos sentidos. El peso es la **distancia en metros** y siempre es ≥ 0:

| Arista | R–A | R–B | A–B | A–P | A–E | B–P | B–C | P–E | P–C | C–E | E–D |
|---|---|---|---|---|---|---|---|---|---|---|---|
| m | 4 | 2 | 1 | 3 | 5 | 7 | 3 | 2 | 2 | 4 | 3 |

- **Origen del AMR:** R (Recepción) · **Destino:** D (Despacho).
- **Bloqueos:** una zona bloqueada elimina el vértice y todas sus aristas; un pasillo bloqueado elimina solo esa arista. Ambos se declaran en `data/planta.json` (escenarios E1–E5).
- Supuestos: los pesos son estáticos durante el cálculo, el AMR ocupa un solo vértice a la vez y no se modelan congestión ni giros.

![Grafo de la planta con las rutas mínimas](../diagramas/planta_ruta.png)

## 2.2 Algoritmo y precondiciones

**Dijkstra** es correcto cuando **todos los pesos son ≥ 0**. Al extraer el vértice *u* con la menor distancia tentativa, ninguna ruta posterior puede mejorarlo, porque añadir aristas nunca resta. Con un peso negativo esa propiedad deja de cumplirse, y por eso `Grafo.agregar_arista` lo rechaza. Para pesos negativos sin ciclos negativos se usaría Bellman–Ford, que cuesta O(VE).

```
DIJKSTRA(G, s, t)
  para cada v ∈ V: dist[v] ← ∞ ; pred[v] ← ∅
  dist[s] ← 0 ; H ← heap con (0, s) ; cerrados ← ∅
  mientras H ≠ ∅:
      (d, u) ← extraer_mín(H)                 // desempate por nombre de vértice
      si u ∈ cerrados: continuar              // entrada obsoleta
      cerrados ← cerrados ∪ {u}
      para cada (u, v, w) ∈ ady[u]:
          si d + w < dist[v]: dist[v] ← d + w ; pred[v] ← {u} ; insertar(H, (dist[v], v))
          si d + w = dist[v]: pred[v] ← pred[v] ∪ {u}        // ruta empatada
  si dist[t] = ∞: devolver "no existe ruta"
  devolver rutas reconstruidas desde t siguiendo pred, y dist[t]
```

- **Terminación:** cada vértice entra a *cerrados* una sola vez y el heap recibe a lo sumo |E| + 1 inserciones (una por relajación exitosa más la inicial). El ciclo hace un número finito de iteraciones.
- **Tiempo:** O((|V| + |E|) log |V|) con heap binario y lista de adyacencia (cada inserción o extracción cuesta O(log |V|)).
- **Espacio:** O(|V| + |E|) para la lista de adyacencia, *dist*, *pred* y el heap.
- **Sin pesos:** BFS encuentra el camino con menos aristas en O(|V| + |E|). En la planta da R → A → E → D (3 pasillos, 12 m), que **no** es el más corto en metros. Este contraste justifica usar Dijkstra.

## 2.3 Resultados (salida de `scripts/ejecutar_todo.py`)

| Escenario | Bloqueos | Ruta(s) mínima(s) | Costo |
|---|---|---|---|
| E1 planta completa | – | R→B→A→**P**→E→D y R→B→A→E→D (empate) | 11 m |
| E2 | pasillo A–E | R→B→A→P→E→D (la ruta de la Figura 5, ahora única) | 11 m |
| E3 | zona P | R→B→A→E→D | 11 m |
| E4 | zonas A y C | R→B→P→E→D | 14 m |
| E5 | zona E | sin ruta (dist[D] = ∞) | – |

**Observación importante:** la ruta resaltada en la Figura 5 (R→B→A→P→E→D = 2+1+3+2+3 = 11 m) es óptima, pero **no es única**: R→B→A→E→D = 2+1+5+3 = 11 m empata. Nuestra implementación guarda todos los predecesores óptimos, informa ambas rutas y, para elegir una sola de forma reproducible, toma la lexicográficamente menor. Si la operación prefiere pasar por Picking, ese criterio de desempate se puede cambiar.

Distancias desde R: R 0, B 2, A 3, C 5, P 6, E 8, D 11.

Pruebas: `tests/test_grafo.py` cubre la ruta normal, el empate, los bloqueos, la ausencia de ruta, el caso límite origen = destino y entradas inválidas (peso negativo, peso no numérico, vértice desconocido, pasillo inexistente).

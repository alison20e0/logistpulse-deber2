"""Grupo A · Casos con algoritmo polinómico conocido (P).

P1 alcanzabilidad (BFS) · P2 ruta de menor tiempo (Dijkstra) · P3 flujo máximo (Edmonds–Karp)
"""
from __future__ import annotations

from collections import deque

from ..grafo import Grafo, rutas_minimas

# ------------------------------------------------------------------ P1 ---
RED_P1 = [("Durán", "Quito"), ("Durán", "Guayaquil"), ("Quito", "Norte"), ("Guayaquil", "Sur")]


def construir_adyacencia(aristas: list[tuple[str, str]]) -> dict[str, list[str]]:
    ady: dict[str, list[str]] = {}
    for u, v in aristas:
        if not u or not v:
            raise ValueError(f"arista inválida: {(u, v)}")
        ady.setdefault(u, []).append(v)
        ady.setdefault(v, [])
    return ady


def alcanzable(ady: dict[str, list[str]], origen: str, destino: str) -> list[str] | None:
    """Decide ALCANZABLE(G, s, t) y devuelve el camino (certificado) si existe.
    BFS: cada vértice entra a la cola una vez -> O(V + E) tiempo, O(V) espacio."""
    if origen not in ady or destino not in ady:
        return None
    padre = {origen: None}
    cola = deque([origen])
    while cola:
        u = cola.popleft()
        if u == destino:
            camino = []
            while u is not None:
                camino.append(u)
                u = padre[u]
            return camino[::-1]
        for v in ady[u]:
            if v not in padre:
                padre[v] = u
                cola.append(v)
    return None


# ------------------------------------------------------------------ P2 ---
TIEMPOS_P2 = [("Quito", "Latacunga", 2), ("Quito", "Ambato", 5),
              ("Latacunga", "Guayaquil", 6), ("Ambato", "Guayaquil", 3)]


def grafo_p2(aristas=TIEMPOS_P2) -> Grafo:
    g = Grafo(dirigido=True)
    for u, v, _ in aristas:
        g.agregar_vertice(u)
        g.agregar_vertice(v)
    for u, v, w in aristas:
        g.agregar_arista(u, v, w)
    return g


def ruta_menor_tiempo(aristas=TIEMPOS_P2, origen="Quito", destino="Guayaquil"):
    """Dijkstra (pesos ≥ 0). Devuelve todas las rutas óptimas y su costo."""
    return rutas_minimas(grafo_p2(aristas), origen, destino)


# ------------------------------------------------------------------ P3 ---
CAP_P3 = [("Planta", "Quito", 7), ("Planta", "Guayaquil", 5), ("Quito", "Clientes", 4),
          ("Guayaquil", "Clientes", 6), ("Quito", "Guayaquil", 2)]


def edmonds_karp(aristas, s: str, t: str):
    """Flujo máximo con caminos aumentantes más cortos (BFS).

    Devuelve (valor, flujo_por_arista, registro, corte_minimo).
    Terminación: cada aumento sube el flujo en ≥ 1 (capacidades enteras) y, más
    fuerte, Edmonds–Karp hace O(V·E) aumentos sin depender de las capacidades.
    Complejidad: O(V·E²) tiempo, O(V + E) espacio (grafo residual).
    """
    cap: dict[str, dict[str, int]] = {}
    for u, v, c in aristas:
        if not isinstance(c, int) or c < 0:
            raise ValueError(f"capacidad inválida {u}->{v}: {c!r}")
        cap.setdefault(u, {}).setdefault(v, 0)
        cap[u][v] += c
        cap.setdefault(v, {}).setdefault(u, 0)     # arista inversa del residual
    if s not in cap or t not in cap:
        raise ValueError("fuente o sumidero desconocido")
    residual = {u: dict(vs) for u, vs in cap.items()}
    valor, registro = 0, []
    while True:
        padre = {s: None}
        q = deque([s])
        while q and t not in padre:
            u = q.popleft()
            for v in sorted(residual[u]):
                if residual[u][v] > 0 and v not in padre:
                    padre[v] = u
                    q.append(v)
        if t not in padre:
            break
        camino, v = [t], t
        while padre[v] is not None:
            v = padre[v]
            camino.append(v)
        camino.reverse()
        cuello = min(residual[a][b] for a, b in zip(camino, camino[1:]))
        for a, b in zip(camino, camino[1:]):
            residual[a][b] -= cuello
            residual[b][a] += cuello
        valor += cuello
        registro.append((camino, cuello, valor))
    # flujo real por arista original = capacidad − residual (si es positivo)
    flujo = {(u, v): cap[u][v] - residual[u][v]
             for u, v, _ in aristas if cap[u][v] - residual[u][v] > 0}
    # corte mínimo: vértices alcanzables desde s en el residual final
    lado_s = set(padre)
    corte = [(u, v, c) for u, v, c in aristas if u in lado_s and v not in lado_s]
    return valor, flujo, registro, corte

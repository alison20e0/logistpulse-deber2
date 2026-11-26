"""Fase B · Planta como grafo ponderado y búsqueda de rutas del AMR.

Separación de responsabilidades:
  - lectura      : cargar_planta()           (JSON -> Grafo)
  - procesamiento: dijkstra(), bfs(), rutas_minimas()
  - presentación : formatear_ruta()          (y scripts/ejecutar_todo.py)
"""
from __future__ import annotations

import heapq
import json
from collections import deque
from dataclasses import dataclass, field
from math import inf
from pathlib import Path


class GrafoInvalido(ValueError):
    pass


@dataclass
class Grafo:
    dirigido: bool = False
    nombres: dict[str, str] = field(default_factory=dict)
    ady: dict[str, list[tuple[str, float]]] = field(default_factory=dict)

    def agregar_vertice(self, v: str, nombre: str = "") -> None:
        self.ady.setdefault(v, [])
        self.nombres.setdefault(v, nombre or v)

    def agregar_arista(self, u: str, v: str, peso: float) -> None:
        if not isinstance(peso, (int, float)) or isinstance(peso, bool):
            raise GrafoInvalido(f"peso no numérico en {u}-{v}: {peso!r}")
        if peso < 0:
            # Dijkstra exige pesos no negativos: con un peso negativo un nodo ya
            # "cerrado" podría mejorar después y el resultado sería incorrecto.
            raise GrafoInvalido(f"peso negativo en {u}-{v}: {peso}")
        if u == v:
            raise GrafoInvalido(f"lazo en {u}")
        for x in (u, v):
            if x not in self.ady:
                raise GrafoInvalido(f"vértice desconocido: {x}")
        self.ady[u].append((v, peso))
        if not self.dirigido:
            self.ady[v].append((u, peso))

    @property
    def V(self) -> int:
        return len(self.ady)

    @property
    def E(self) -> int:
        total = sum(len(l) for l in self.ady.values())
        return total if self.dirigido else total // 2

    def sin(self, zonas: set[str] = frozenset(), pasillos: set[frozenset] = frozenset()) -> "Grafo":
        """Copia del grafo sin las zonas/pasillos bloqueados. O(V + E)."""
        g = Grafo(dirigido=self.dirigido)
        for v, n in self.nombres.items():
            if v not in zonas:
                g.agregar_vertice(v, n)
        vistos = set()
        for u, lista in self.ady.items():
            for v, w in lista:
                if u in zonas or v in zonas or frozenset((u, v)) in pasillos:
                    continue
                clave = (u, v) if self.dirigido else frozenset((u, v))
                if clave in vistos:
                    continue
                vistos.add(clave)
                g.agregar_arista(u, v, w)
        return g


def cargar_planta(ruta: str | Path) -> tuple[Grafo, dict]:
    datos = json.loads(Path(ruta).read_text(encoding="utf-8"))
    g = Grafo(dirigido=bool(datos.get("dirigido", False)))
    for v, nombre in datos["vertices"].items():
        g.agregar_vertice(v, nombre)
    for u, v, w in datos["aristas"]:
        g.agregar_arista(u, v, w)
    return g, datos


def dijkstra(g: Grafo, origen: str) -> tuple[dict[str, float], dict[str, list[str]]]:
    """Distancias mínimas desde origen y TODOS los predecesores óptimos.

    Tiempo O((V + E) log V) con heap binario; espacio O(V + E) (predecesores).
    Terminación: cada vértice se cierra una sola vez (conjunto 'cerrados') y cada
    arista se relaja a lo sumo una vez por extremo cerrado; el heap recibe como
    máximo E + 1 inserciones, por lo que el ciclo hace un número finito de pasos.
    Desempate reproducible: el heap ordena por (distancia, nombre del vértice).
    """
    if origen not in g.ady:
        raise GrafoInvalido(f"origen desconocido: {origen}")
    dist = {v: inf for v in g.ady}
    pred: dict[str, list[str]] = {v: [] for v in g.ady}
    dist[origen] = 0
    cola = [(0, origen)]
    cerrados: set[str] = set()
    while cola:
        d, u = heapq.heappop(cola)
        if u in cerrados:
            continue                      # entrada obsoleta del heap
        cerrados.add(u)
        for v, w in g.ady[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                pred[v] = [u]
                heapq.heappush(cola, (nd, v))
            elif nd == dist[v] and u not in pred[v]:
                pred[v].append(u)        # empate: otra ruta igualmente óptima
    for v in pred:
        pred[v].sort()
    return dist, pred


def ruta_minima(g: Grafo, origen: str, destino: str) -> tuple[list[str] | None, float]:
    """Una ruta mínima (la lexicográficamente menor entre las empatadas)."""
    rutas, costo = rutas_minimas(g, origen, destino)
    return (rutas[0] if rutas else None), costo


def rutas_minimas(g: Grafo, origen: str, destino: str) -> tuple[list[list[str]], float]:
    if destino not in g.ady:
        raise GrafoInvalido(f"destino desconocido: {destino}")
    dist, pred = dijkstra(g, origen)
    if dist[destino] == inf:
        return [], inf                    # no existe ruta
    rutas: list[list[str]] = []

    def retroceder(v: str, sufijo: list[str]) -> None:
        if v == origen:
            rutas.append([origen] + sufijo)
            return
        for u in pred[v]:
            retroceder(u, [v] + sufijo)

    retroceder(destino, [])
    rutas.sort()
    return rutas, dist[destino]


def bfs(g: Grafo, origen: str, destino: str) -> list[str] | None:
    """Camino con MENOS aristas (ignora pesos). O(V + E) tiempo, O(V) espacio."""
    if origen not in g.ady or destino not in g.ady:
        raise GrafoInvalido("origen o destino desconocido")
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
        for v, _ in sorted(g.ady[u]):
            if v not in padre:
                padre[v] = u
                cola.append(v)
    return None


def costo_ruta(g: Grafo, ruta: list[str]) -> float:
    """Verificador de una ruta propuesta: O(longitud · grado)."""
    total = 0
    for u, v in zip(ruta, ruta[1:]):
        pesos = [w for x, w in g.ady.get(u, []) if x == v]
        if not pesos:
            raise GrafoInvalido(f"no existe el pasillo {u}-{v}")
        total += min(pesos)
    return total


def formatear_ruta(ruta: list[str] | None, costo: float, unidad: str = "m") -> str:
    if not ruta:
        return "sin ruta (destino inalcanzable)"
    return " → ".join(ruta) + f"  ({costo:g} {unidad})"

# P1 · Alcanzabilidad con BFS. Entrada: lista de tramos dirigidos. O(V+E) tiempo, O(V) espacio.
from collections import deque

def construir(tramos):
    g = {}
    for u, v in tramos:
        g.setdefault(u, []).append(v)
        g.setdefault(v, [])
    return g

def alcanzable(g, origen, destino):
    if origen not in g or destino not in g:
        return None
    padre, cola = {origen: None}, deque([origen])
    while cola:                          # termina: cada vértice entra una sola vez
        u = cola.popleft()
        if u == destino:
            camino = []
            while u is not None:
                camino.append(u); u = padre[u]
            return camino[::-1]          # certificado del "Sí"
        for v in g[u]:
            if v not in padre:
                padre[v] = u; cola.append(v)
    return None                          # cola vacía -> "No"

red = construir([('Durán','Quito'), ('Durán','Guayaquil'), ('Quito','Norte'), ('Guayaquil','Sur')])
assert alcanzable(red, 'Durán', 'Norte') == ['Durán', 'Quito', 'Norte']    # alcanzable
assert alcanzable(red, 'Quito', 'Sur') is None                               # no alcanzable
assert alcanzable(construir([('Durán','Quito'), ('Durán','Guayaquil'), ('Guayaquil','Sur')]), 'Durán', 'Norte') is None  # vía cerrada
assert alcanzable(red, 'Durán', 'Durán') == ['Durán']                       # límite
print(alcanzable(red, 'Durán', 'Norte'))   # ['Durán', 'Quito', 'Norte']

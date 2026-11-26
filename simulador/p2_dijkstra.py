# P2 · Dijkstra (pesos >= 0). O((V+E) log V) tiempo, O(V+E) espacio. Guarda pred[] para reconstruir.
import heapq

def dijkstra(g, origen):
    for u in g:
        for _, w in g[u]:
            if w < 0:
                raise ValueError('Dijkstra no admite pesos negativos (usar Bellman–Ford)')
    dist = {v: float('inf') for v in g}; pred = {v: None for v in g}
    dist[origen] = 0; cola = [(0, origen)]; cerrados = set()
    while cola:
        d, u = heapq.heappop(cola)
        if u in cerrados:
            continue
        cerrados.add(u)                  # cada vértice se cierra una vez -> termina
        for v, w in g[u]:
            if d + w < dist[v]:
                dist[v], pred[v] = d + w, u
                heapq.heappush(cola, (dist[v], v))
    return dist, pred

def ruta(pred, destino):
    r = []
    while destino is not None:
        r.append(destino); destino = pred[destino]
    return r[::-1]

g = {'Quito': [('Latacunga', 2), ('Ambato', 5)], 'Latacunga': [('Guayaquil', 6)],
     'Ambato': [('Guayaquil', 3)], 'Guayaquil': []}
dist, pred = dijkstra(g, 'Quito')
assert dist['Guayaquil'] == 8            # empate: Quito-Latacunga-Guayaquil y Quito-Ambato-Guayaquil
try:
    dijkstra({'a': [('b', -1)], 'b': []}, 'a'); assert False
except ValueError:
    pass                                 # entrada inválida rechazada
print(dist, ruta(pred, 'Guayaquil'))     # 8 h, ['Quito', 'Latacunga', 'Guayaquil']

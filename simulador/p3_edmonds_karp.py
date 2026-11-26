# P3 · Edmonds–Karp. O(V·E²) tiempo, O(V+E) espacio. Imprime el registro de aumentos.
from collections import deque

def edmonds_karp(tramos, s, t):
    r = {}
    for u, v, c in tramos:
        r.setdefault(u, {}); r.setdefault(v, {})
        r[u][v] = r[u].get(v, 0) + c; r[v].setdefault(u, 0)
    flujo = 0
    while True:
        padre, q = {s: None}, deque([s])
        while q and t not in padre:      # BFS: camino aumentante más corto
            u = q.popleft()
            for v, c in r[u].items():
                if c > 0 and v not in padre:
                    padre[v] = u; q.append(v)
        if t not in padre:
            return flujo                 # no hay camino aumentante: flujo máximo
        camino, v = [], t
        while v != s:
            camino.append((padre[v], v)); v = padre[v]
        cuello = min(r[a][b] for a, b in camino)
        for a, b in camino:
            r[a][b] -= cuello; r[b][a] += cuello   # arista directa e inversa
        flujo += cuello
        print('aumento', [a for a, _ in reversed(camino)] + [t], '+', cuello, '=', flujo)

red = [('Planta','Quito',7), ('Planta','Guayaquil',5), ('Quito','Clientes',4),
       ('Guayaquil','Clientes',6), ('Quito','Guayaquil',2)]
f = edmonds_karp(red, 'Planta', 'Clientes')
assert f == 10 == 4 + 6                  # = capacidad del corte {Quito->Clientes, Guayaquil->Clientes}
assert edmonds_karp([('a','b',3)], 'b', 'a') == 0   # límite: sin camino
print('flujo máximo:', f)                 # 10 camiones/día (no 12 = 7+5)

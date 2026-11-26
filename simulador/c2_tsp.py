# C2 · TSP de DECISIÓN: ¿existe un recorrido cerrado con costo <= L? Búsqueda O(n!·n), verificación O(n).
from itertools import permutations

def costo(d, r):
    return sum(d[r[i]][r[i + 1]] for i in range(len(r) - 1))

def verificar(d, L, r):
    n = len(d)
    return len(r) == n + 1 and r[0] == r[-1] and sorted(r[:-1]) == list(range(n)) and costo(d, r) <= L

def existe_recorrido(d, L):          # se detiene en el primer recorrido válido (decisión, no optimización)
    for p in permutations(range(1, len(d))):
        r = [0, *p, 0]
        if costo(d, r) <= L:
            return r, costo(d, r)
    return None

d = [[0,4,8],[4,0,3],[8,3,0]]        # Planta, Quito, Guayaquil (km)
res = existe_recorrido(d, 20)
assert res == ([0, 1, 2, 0], 15) and verificar(d, 20, res[0])
assert existe_recorrido(d, 14) is None              # límite: L menor que el óptimo
assert not verificar(d, 20, [0, 1, 1, 0])          # repite un centro
print(res)                                          # ([0, 1, 2, 0], 15)

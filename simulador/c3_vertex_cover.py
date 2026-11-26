# C3 · Vertex Cover: ¿<= k zonas cubren todos los corredores? Búsqueda O(2^V·E), verificador O(V+E).
from itertools import combinations

def verificar(corredores, k, S):
    S = set(S)
    return len(S) <= k and all(u in S or v in S for u, v in corredores)

def buscar(corredores, k):
    zonas = sorted({z for e in corredores for z in e})
    for t in range(min(k, len(zonas)) + 1):        # ramifica por tamaño creciente
        for S in combinations(zonas, t):
            if verificar(corredores, k, S):
                return set(S)
    return None

def aprox_2(corredores):                            # emparejamiento maximal: |S| <= 2·OPT
    S = set()
    for u, v in corredores:
        if u not in S and v not in S:
            S |= {u, v}
    return S

corr = [('A','B'), ('B','C')]
S = buscar(corr, 1)
assert S == {'B'} and verificar(corr, 1, S)
assert buscar(corr, 0) is None                      # límite k = 0
assert not verificar(corr, 1, {'A'})                # deja B-C sin cubrir
print('cobertura:', S, '| 2-aprox:', aprox_2(corr))

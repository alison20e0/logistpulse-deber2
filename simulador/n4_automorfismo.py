# N4 · Automorfismo no trivial: búsqueda O(n!·n²), verificador O(n²).
from itertools import permutations

def verificar(A, p):
    n = len(A)
    return (sorted(p) == list(range(n)) and list(p) != list(range(n))
            and all(A[i][j] == A[p[i]][p[j]] for i in range(n) for j in range(n)))

def buscar(A):
    for p in permutations(range(len(A))):
        if verificar(A, p):
            return list(p)
    return None          # se agotaron las n!-1 permutaciones -> "No"

triangulo = [[0,1,1],[1,0,1],[1,1,0]]
p = buscar(triangulo)
assert p == [0, 2, 1] and verificar(triangulo, p)
assert not verificar(triangulo, [0, 1, 2])                     # la identidad no cuenta
asim = [[0,1,1,1,0,0],[1,0,1,0,1,0],[1,1,0,0,0,0],[1,0,0,0,0,1],[0,1,0,0,0,0],[0,0,0,1,0,0]]
assert buscar(asim) is None                                    # grafo asimétrico
print('automorfismo:', p)

# N1 · Isomorfismo: búsqueda O(n!·n²) + verificador del certificado O(n²).
from itertools import permutations

def verificar(A, B, p):                  # certificado: biyección p
    n = len(A)
    return sorted(p) == list(range(n)) and all(A[i][j] == B[p[i]][p[j]] for i in range(n) for j in range(n))

def buscar(A, B):
    if len(A) != len(B) or sorted(map(sum, A)) != sorted(map(sum, B)):
        return None                      # poda: secuencias de grados distintas
    for p in permutations(range(len(A))):
        if verificar(A, B, p):
            return list(p)
    return None

A = [[0,1,0],[1,0,1],[0,1,0]]
B = [[0,1,1],[1,0,0],[1,0,0]]
p = buscar(A, B)
assert p == [1, 0, 2] and verificar(A, B, p)
assert not verificar(A, B, [0, 1, 2])                    # certificado falso
assert buscar(A, [[0,1,1],[1,0,1],[1,1,0]]) is None      # no isomorfos
print('isomorfos:', p is not None, 'certificado:', p)

"""Grupo B · Pertenencia a NP mediante certificado + verificador polinómico.

Para cada caso hay dos funciones SEPARADAS:
  buscar_*    : encuentra un certificado (puede ser exponencial en el tamaño de la entrada)
  verificar_* : comprueba un certificado dado (polinómico) -> esto prueba pertenencia a NP.
Que exista el verificador NO prueba que el problema sea difícil ni NP-completo.
"""
from __future__ import annotations

from itertools import permutations


def _validar_matriz(A) -> int:
    n = len(A)
    for i, fila in enumerate(A):
        if len(fila) != n:
            raise ValueError("la matriz de adyacencia debe ser cuadrada")
        for j, x in enumerate(fila):
            if x not in (0, 1):
                raise ValueError("la matriz debe ser 0/1")
            if A[j][i] != x:
                raise ValueError("el grafo debe ser no dirigido (matriz simétrica)")
        if fila[i] != 0:
            raise ValueError("no se admiten lazos")
    return n


# ------------------------------------------------------- N1 isomorfismo ---
RED_A = [[0, 1, 0], [1, 0, 1], [0, 1, 0]]      # camino 0-1-2 (centro 1)
RED_B = [[0, 1, 1], [1, 0, 0], [1, 0, 0]]      # camino 1-0-2 (centro 0)


def verificar_isomorfismo(A, B, p) -> bool:
    """Certificado: biyección p (lista). Verificación O(n²)."""
    n = _validar_matriz(A)
    if _validar_matriz(B) != n or sorted(p) != list(range(n)):
        return False
    return all(A[i][j] == B[p[i]][p[j]] for i in range(n) for j in range(n))


def buscar_isomorfismo(A, B):
    """Búsqueda exhaustiva con poda por grados. Peor caso O(n!·n²)."""
    n = _validar_matriz(A)
    if _validar_matriz(B) != n:
        return None
    ga, gb = [sum(f) for f in A], [sum(f) for f in B]
    if sorted(ga) != sorted(gb):          # invariante: misma secuencia de grados
        return None
    for p in permutations(range(n)):
        if all(ga[i] == gb[p[i]] for i in range(n)) and verificar_isomorfismo(A, B, list(p)):
            return list(p)
    return None


# --------------------------------------------------- N2 factor acotado ---
def verificar_factor(N: int, B: int, d: int) -> bool:
    """Certificado: d. Una división de números de L = log2 N bits: O(L²)."""
    return isinstance(d, int) and 2 <= d <= B and N % d == 0


def buscar_factor(N: int, B: int) -> int | None:
    """Prueba d = 2..min(B, N−1). O(B·L²): B puede ser ~2^(L/2) -> exponencial en L."""
    if not (isinstance(N, int) and isinstance(B, int)) or N < 2 or B < 0:
        raise ValueError("se requiere N ≥ 2 y B ≥ 0 enteros")
    for d in range(2, min(B, N - 1) + 1):
        if N % d == 0:
            return d
    return None


# --------------------------------------------- N3 log discreto acotado ---
def verificar_log_discreto(p: int, g: int, h: int, B: int, x: int) -> bool:
    """Certificado: x. pow(g, x, p) por cuadrados repetidos: O(log x) productos
    de log p bits -> O(log B · (log p)²): polinómico en el tamaño de la entrada."""
    return isinstance(x, int) and 0 <= x <= B and pow(g, x, p) == h % p


def buscar_log_discreto(p: int, g: int, h: int, B: int) -> int | None:
    """Recorre x = 0..B acumulando g^x mod p: O(B·(log p)²), exponencial en log B."""
    if p < 2 or B < 0:
        raise ValueError("parámetros inválidos")
    valor, objetivo = 1 % p, h % p
    for x in range(B + 1):
        if valor == objetivo:
            return x
        valor = (valor * g) % p
    return None


# ------------------------------------------- N4 automorfismo no trivial ---
TRIANGULO = [[0, 1, 1], [1, 0, 1], [1, 1, 0]]
# Grafo asimétrico de 6 vértices (solo admite la identidad): sirve de caso "No".
ASIMETRICO_6 = [   # aristas 0-1, 0-2, 0-3, 1-2, 1-4, 3-5
    [0, 1, 1, 1, 0, 0],
    [1, 0, 1, 0, 1, 0],
    [1, 1, 0, 0, 0, 0],
    [1, 0, 0, 0, 0, 1],
    [0, 1, 0, 0, 0, 0],
    [0, 0, 0, 1, 0, 0],
]


def verificar_automorfismo(A, p) -> bool:
    """Certificado: permutación p ≠ identidad que preserva adyacencias. O(n²)."""
    n = _validar_matriz(A)
    if sorted(p) != list(range(n)) or list(p) == list(range(n)):
        return False
    return all(A[i][j] == A[p[i]][p[j]] for i in range(n) for j in range(n))


def buscar_automorfismo(A):
    """Enumera las n! permutaciones (salta la identidad). O(n!·n²)."""
    n = _validar_matriz(A)
    for p in permutations(range(n)):
        if list(p) != list(range(n)) and verificar_automorfismo(A, list(p)):
            return list(p)
    return None

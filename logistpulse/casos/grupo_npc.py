"""Grupo C · Problemas NP-completos: verificador + búsqueda exacta (instancias
pequeñas) + heurística/aproximación + la reducción polinómica usada como evidencia.

C1 3-SAT (asignación de vehículos a franjas)
C2 TSP de decisión (recorrido con costo ≤ L)
C3 Vertex Cover (≤ k equipos que cubren todos los corredores)
"""
from __future__ import annotations

from itertools import combinations, permutations

# ================================================================ C1 SAT ===
# Variables de decisión (verdadero = la condición se cumple):
#   1 R1M: refrigerado R1 carga en la franja de la mañana (falso = tarde)
#   2 R2M: refrigerado R2 carga en la mañana
#   3 S1M: camión seco S1 carga en la mañana
#   4 AND: el andén 2 (único con frío) se usa en la mañana
#   5 EXT: se habilita un turno extra de estibadores en la tarde
VARIABLES_C1 = {1: "R1M", 2: "R2M", 3: "S1M", 4: "AND", 5: "EXT"}
REGLAS_C1 = [
    ([1, 2, 3], "al menos un camión sale en la mañana (pedido urgente)"),
    ([-1, -2], "R1 y R2 no pueden cargar a la vez en la mañana (un solo andén frío)"),
    ([-1, 4], "si R1 va en la mañana, el andén frío debe estar en la mañana"),
    ([-2, 4], "si R2 va en la mañana, el andén frío debe estar en la mañana"),
    ([1, 2, -4], "si el andén frío se reserva en la mañana, algún refrigerado lo usa"),
    ([3, 5, -1], "si R1 va temprano, S1 también va temprano o se pide turno extra"),
    ([-3, -4, 5], "S1 y el andén frío en la mañana saturan personal: requiere turno extra"),
    ([-5, 1, 2], "el turno extra solo se aprueba si hay algún refrigerado en la mañana"),
]
CLAUSULAS_C1 = [c for c, _ in REGLAS_C1]
# Variante sin solución: se exige además que ningún refrigerado vaya en la mañana
# y que tampoco salga S1 en la mañana.
CLAUSULAS_C1_INSAT = CLAUSULAS_C1 + [[-1], [-2], [-3]]


def _validar_cnf(clausulas, n):
    for c in clausulas:
        if not c or any((not isinstance(l, int)) or l == 0 or abs(l) > n for l in c):
            raise ValueError(f"cláusula inválida: {c}")


def verificar_sat(clausulas, asignacion: dict[int, bool]) -> bool:
    """Certificado: asignación. O(m·k) con m cláusulas de ≤ k literales."""
    return all(any(asignacion.get(abs(l)) == (l > 0) for l in c) for c in clausulas)


def dpll(clausulas, n):
    """DPLL: propagación unitaria + literal puro + ramificación.
    Exacto. Peor caso O(2^n · m); termina porque cada rama fija ≥ 1 variable."""
    _validar_cnf(clausulas, n)
    contador = {"nodos": 0}

    def simplificar(cls, lit):
        nuevas = []
        for c in cls:
            if lit in c:
                continue
            r = [l for l in c if l != -lit]
            if not r:
                return None              # cláusula vacía -> conflicto
            nuevas.append(r)
        return nuevas

    def resolver(cls, asig):
        contador["nodos"] += 1
        cambio = True
        while cambio:                    # propagación unitaria y literales puros
            cambio = False
            for c in cls:
                if len(c) == 1:
                    l = c[0]
                    asig[abs(l)] = l > 0
                    cls = simplificar(cls, l)
                    if cls is None:
                        return None
                    cambio = True
                    break
            if not cambio and cls:
                lits = {l for c in cls for l in c}
                puros = [l for l in lits if -l not in lits]
                if puros:
                    for l in puros:
                        asig[abs(l)] = l > 0
                        cls = simplificar(cls, l)
                    cambio = True
        if not cls:
            return asig
        var = abs(cls[0][0])
        for valor in (True, False):
            lit = var if valor else -var
            sub = simplificar(cls, lit)
            if sub is not None:
                r = resolver(sub, {**asig, var: valor})
                if r is not None:
                    return r
        return None

    r = resolver([list(c) for c in clausulas], {})
    if r is not None:
        for v in range(1, n + 1):
            r.setdefault(v, False)       # variables libres: cualquier valor sirve
    return r, contador["nodos"]


def sat_fuerza_bruta(clausulas, n):
    """Enumeración de las 2^n asignaciones: O(2^n · m). Para comparar con DPLL."""
    from itertools import product
    _validar_cnf(clausulas, n)
    for bits in product([False, True], repeat=n):
        a = {i + 1: bits[i] for i in range(n)}
        if verificar_sat(clausulas, a):
            return a
    return None


def sat_a_3sat(clausulas, n):
    """Reducción SAT ≤p 3-SAT (Karp): una cláusula (l1 ∨ … ∨ lk), k > 3, se
    reemplaza por (l1 ∨ l2 ∨ y1)(¬y1 ∨ l3 ∨ y2)…(¬y_{k−3} ∨ l_{k−1} ∨ lk).
    Tamaño de salida O(Σ|c|): polinómica; preserva satisfacibilidad."""
    salida, siguiente = [], n + 1
    for c in clausulas:
        if len(c) <= 3:
            salida.append(list(c))
            continue
        y = siguiente
        salida.append([c[0], c[1], y])
        for l in c[2:-2]:
            salida.append([-y, l, y + 1])
            y += 1
        salida.append([-y, c[-2], c[-1]])
        siguiente = y + 1
    return salida, siguiente - 1


# ================================================================ C2 TSP ===
DIST_C2 = [[0, 4, 8], [4, 0, 3], [8, 3, 0]]          # Planta, Quito, Guayaquil
NOMBRES_C2 = ["Planta", "Quito", "Guayaquil"]
LIMITE_C2 = 20
# Instancia mayor (6 centros) para comparar exacto vs heurística.
DIST_C2_6 = [
    [0, 2, 9, 10, 7, 3],
    [2, 0, 6, 4, 3, 8],
    [9, 6, 0, 8, 5, 6],
    [10, 4, 8, 0, 6, 9],
    [7, 3, 5, 6, 0, 4],
    [3, 8, 6, 9, 4, 0],
]


def _validar_dist(d):
    n = len(d)
    if n < 2 or any(len(f) != n for f in d):
        raise ValueError("matriz de distancias cuadrada con n ≥ 2")
    if any(d[i][j] < 0 for i in range(n) for j in range(n)):
        raise ValueError("distancias negativas no permitidas")
    return n


def costo_recorrido(d, recorrido) -> float:
    return sum(d[a][b] for a, b in zip(recorrido, recorrido[1:]))


def verificar_tsp(d, L, recorrido) -> bool:
    """Certificado: recorrido cerrado. Verifica que visite cada centro una sola
    vez, vuelva al inicio y cueste ≤ L. O(n)."""
    n = _validar_dist(d)
    if len(recorrido) != n + 1 or recorrido[0] != recorrido[-1]:
        return False
    if sorted(recorrido[:-1]) != list(range(n)):
        return False
    return costo_recorrido(d, recorrido) <= L


def tsp_decision(d, L):
    """Versión de DECISIÓN: se detiene en el primer recorrido con costo ≤ L.
    Fija el centro 0 como salida: (n−1)! recorridos, O(n!·n) peor caso."""
    n = _validar_dist(d)
    for perm in permutations(range(1, n)):
        r = (0,) + perm + (0,)
        c = costo_recorrido(d, r)
        if c <= L:
            return list(r), c
    return None


def tsp_optimo(d):
    """Versión de OPTIMIZACIÓN exacta con Held–Karp: O(n²·2^n) tiempo, O(n·2^n) espacio."""
    n = _validar_dist(d)
    dp = {(1, 0): (0, None)}
    for tam in range(2, n + 1):
        for sub in combinations(range(1, n), tam - 1):
            mask = 1 | sum(1 << i for i in sub)
            for j in sub:
                prev = mask & ~(1 << j)
                mejor = min(((dp[(prev, k)][0] + d[k][j], k)
                             for k in range(n) if (prev, k) in dp), default=None)
                if mejor:
                    dp[(mask, j)] = mejor
    full = (1 << n) - 1
    costo, ult = min((dp[(full, j)][0] + d[j][0], j) for j in range(1, n))
    camino, mask, j = [], full, ult
    while j != 0:                        # reconstrucción por predecesores
        camino.append(j)
        prev = dp[(mask, j)][1]
        mask &= ~(1 << j)
        j = prev
    return [0] + camino[::-1] + [0], costo


def tsp_vecino_mas_cercano(d):
    """Heurística O(n²): rápida pero SIN garantía de optimalidad. Si su costo
    ≤ L responde 'Sí' con certificado; si no, no puede afirmar 'No'."""
    n = _validar_dist(d)
    ruta, vis = [0], {0}
    while len(ruta) < n:
        u = ruta[-1]
        v = min((j for j in range(n) if j not in vis), key=lambda j: (d[u][j], j))
        ruta.append(v)
        vis.add(v)
    ruta.append(0)
    return ruta, costo_recorrido(d, ruta)


def ciclo_hamiltoniano_a_tsp(n, aristas):
    """Reducción HAM-CYCLE ≤p TSP-decisión: peso 1 si la arista está en G, 2 si
    no; L = n. G tiene ciclo hamiltoniano ⇔ existe recorrido de costo ≤ n. O(n²)."""
    E = {frozenset(e) for e in aristas}
    d = [[0 if i == j else (1 if frozenset((i, j)) in E else 2) for j in range(n)] for i in range(n)]
    return d, n


# ======================================================= C3 Vertex Cover ===
CORREDORES_C3 = [("A", "B"), ("B", "C")]
K_C3 = 1
CORREDORES_C3_GRANDE = [("Z1", "Z2"), ("Z1", "Z3"), ("Z2", "Z3"), ("Z3", "Z4"),
                        ("Z4", "Z5"), ("Z5", "Z6"), ("Z4", "Z6"), ("Z2", "Z7")]


def _validar_aristas(aristas):
    for e in aristas:
        if len(e) != 2 or e[0] == e[1]:
            raise ValueError(f"corredor inválido: {e}")


def verificar_cobertura(aristas, k, seleccion) -> bool:
    """Certificado: conjunto de zonas. |S| ≤ k y toda arista toca S. O(V + E)."""
    _validar_aristas(aristas)
    S = set(seleccion)
    return len(S) <= k and all(u in S or v in S for u, v in aristas)


def vertex_cover_exacto(aristas, k):
    """Prueba subconjuntos de tamaño 0..k: O(Σ_{i≤k} C(V,i) · E) ⊆ O(2^V · E)."""
    _validar_aristas(aristas)
    if k < 0:
        raise ValueError("k debe ser ≥ 0")
    vertices = sorted({x for e in aristas for x in e})
    for tam in range(0, min(k, len(vertices)) + 1):
        for S in combinations(vertices, tam):
            if verificar_cobertura(aristas, k, S):
                return set(S)
    return None


def vertex_cover_2aprox(aristas):
    """Aproximación clásica por emparejamiento maximal: O(V + E); |S| ≤ 2·OPT."""
    _validar_aristas(aristas)
    S = set()
    for u, v in aristas:
        if u not in S and v not in S:
            S |= {u, v}
    return S


def conjunto_independiente_a_vc(vertices, aristas, j):
    """Reducción INDEPENDENT-SET ≤p VERTEX-COVER: I es independiente ⇔ V∖I es
    cobertura. (G, j) ↦ (G, |V| − j). O(V + E)."""
    return aristas, len(vertices) - j

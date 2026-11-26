import random
from itertools import permutations

import pytest

from logistpulse.casos import grupo_np as N
from logistpulse.casos import grupo_npc as C
from logistpulse.casos import grupo_p as P


# ---------------------------------------------------------------- P ---
def test_p1_alcanzable_y_no_alcanzable():
    ady = P.construir_adyacencia(P.RED_P1)
    assert P.alcanzable(ady, "Durán", "Norte") == ["Durán", "Quito", "Norte"]
    assert P.alcanzable(ady, "Quito", "Sur") is None
    assert P.alcanzable(ady, "Norte", "Durán") is None          # grafo dirigido
    assert P.alcanzable(ady, "Durán", "Durán") == ["Durán"]      # límite
    assert P.alcanzable(ady, "Durán", "Loja") is None            # nodo inexistente


def test_p1_arista_invalida():
    with pytest.raises(ValueError):
        P.construir_adyacencia([("Durán", "")])


def test_p2_empate_de_rutas():
    rutas, costo = P.ruta_menor_tiempo()
    assert costo == 8 and len(rutas) == 2


def test_p2_peso_negativo_rechazado():
    with pytest.raises(ValueError):
        P.ruta_menor_tiempo([("Quito", "Ambato", -1)], "Quito", "Ambato")


def test_p3_flujo_maximo_y_corte():
    val, flujo, _, corte = P.edmonds_karp(P.CAP_P3, "Planta", "Clientes")
    assert val == 10 == sum(c for *_, c in corte)                 # flujo = corte mínimo
    for u, v, c in P.CAP_P3:
        assert 0 <= flujo.get((u, v), 0) <= c                     # capacidades
    for nodo in ("Quito", "Guayaquil"):                           # conservación
        entra = sum(f for (u, v), f in flujo.items() if v == nodo)
        sale = sum(f for (u, v), f in flujo.items() if u == nodo)
        assert entra == sale
    assert sum(c for u, _, c in P.CAP_P3 if u == "Planta") == 12  # 12 ≠ 10: salida ≠ flujo real


def test_p3_capacidad_invalida():
    with pytest.raises(ValueError):
        P.edmonds_karp([("a", "b", -2)], "a", "b")


# --------------------------------------------------------------- NP ---
def test_n1_isomorfismo():
    p = N.buscar_isomorfismo(N.RED_A, N.RED_B)
    assert p and N.verificar_isomorfismo(N.RED_A, N.RED_B, p)
    assert not N.verificar_isomorfismo(N.RED_A, N.RED_B, [0, 1, 2])   # certificado falso
    assert N.buscar_isomorfismo(N.RED_A, N.TRIANGULO) is None          # 2 vs 3 aristas


def test_n1_matriz_invalida():
    with pytest.raises(ValueError):
        N.buscar_isomorfismo([[0, 1], [0, 0]], [[0, 1], [1, 0]])


def test_n2_factor():
    assert N.buscar_factor(91, 10) == 7 and N.verificar_factor(91, 10, 7)
    assert not N.verificar_factor(91, 10, 13)          # divide pero fuera de B
    assert N.buscar_factor(97, 10) is None             # primo
    assert N.buscar_factor(4, 2) == 2                  # límite d = B
    with pytest.raises(ValueError):
        N.buscar_factor(1, 5)


def test_n3_log_discreto():
    assert N.buscar_log_discreto(23, 5, 8, 10) == 6
    assert N.verificar_log_discreto(23, 5, 8, 10, 6)
    assert N.buscar_log_discreto(23, 5, 8, 5) is None  # límite: x=6 queda fuera
    assert N.buscar_log_discreto(23, 5, 1, 0) == 0     # g^0 = 1
    assert not N.verificar_log_discreto(23, 5, 8, 10, 11)


def test_n4_automorfismo():
    p = N.buscar_automorfismo(N.TRIANGULO)
    assert p and N.verificar_automorfismo(N.TRIANGULO, p)
    assert N.buscar_automorfismo(N.ASIMETRICO_6) is None
    assert not N.verificar_automorfismo(N.TRIANGULO, [0, 1, 2])   # identidad no cuenta


# ------------------------------------------------------ NP-completo ---
def test_c1_sat():
    a, _ = C.dpll(C.CLAUSULAS_C1, 5)
    assert a and C.verificar_sat(C.CLAUSULAS_C1, a)
    assert C.dpll(C.CLAUSULAS_C1_INSAT, 5)[0] is None
    assert C.sat_fuerza_bruta(C.CLAUSULAS_C1_INSAT, 5) is None
    ejemplo = [[1, -2], [2, 3]]                         # cláusulas del simulador
    assert C.verificar_sat(ejemplo, C.dpll(ejemplo, 3)[0])


def test_c1_dpll_coincide_con_fuerza_bruta_aleatorio():
    rnd = random.Random(2026)
    for _ in range(200):
        n = rnd.randint(1, 6)
        cls = [[rnd.choice([1, -1]) * rnd.randint(1, n) for _ in range(rnd.randint(1, 3))]
               for _ in range(rnd.randint(1, 12))]
        assert (C.dpll(cls, n)[0] is None) == (C.sat_fuerza_bruta(cls, n) is None)


def test_c1_reduccion_sat_a_3sat_preserva_satisfacibilidad():
    cls = [[1, 2, 3, 4, 5], [-1, -2], [-3, -4, -5, 1]]
    tres, m = C.sat_a_3sat(cls, 5)
    assert all(len(c) <= 3 for c in tres)
    assert (C.sat_fuerza_bruta(cls, 5) is None) == (C.sat_fuerza_bruta(tres, m) is None)


def test_c1_clausula_invalida():
    with pytest.raises(ValueError):
        C.dpll([[0]], 1)


def test_c2_tsp():
    r, c = C.tsp_decision(C.DIST_C2, C.LIMITE_C2)
    assert c == 15 and C.verificar_tsp(C.DIST_C2, 20, r)
    assert C.tsp_decision(C.DIST_C2, 14) is None                    # límite: L < óptimo
    assert C.tsp_decision(C.DIST_C2, 15) is not None                # límite: L = óptimo
    assert not C.verificar_tsp(C.DIST_C2, 20, [0, 1, 1, 0])         # repite centro


def test_c2_held_karp_vs_fuerza_bruta_y_heuristica():
    d = C.DIST_C2_6
    bruto = min(C.costo_recorrido(d, (0,) + p + (0,)) for p in permutations(range(1, 6)))
    ruta, opt = C.tsp_optimo(d)
    assert opt == bruto == C.costo_recorrido(d, ruta) == 26
    _, h = C.tsp_vecino_mas_cercano(d)
    assert h >= opt                                   # la heurística no garantiza óptimo


def test_c2_reduccion_ham_a_tsp():
    d, L = C.ciclo_hamiltoniano_a_tsp(4, [(0, 1), (1, 2), (2, 3), (3, 0)])   # ciclo C4
    assert C.tsp_decision(d, L) is not None
    d, L = C.ciclo_hamiltoniano_a_tsp(4, [(0, 1), (0, 2), (0, 3)])            # estrella
    assert C.tsp_decision(d, L) is None


def test_c2_distancia_negativa():
    with pytest.raises(ValueError):
        C.tsp_decision([[0, -1], [-1, 0]], 5)


def test_c3_vertex_cover():
    S = C.vertex_cover_exacto(C.CORREDORES_C3, 1)
    assert S == {"B"} and C.verificar_cobertura(C.CORREDORES_C3, 1, S)
    assert C.vertex_cover_exacto(C.CORREDORES_C3, 0) is None       # límite k = 0
    assert not C.verificar_cobertura(C.CORREDORES_C3, 1, {"A"})    # deja B-C sin cubrir
    g = C.CORREDORES_C3_GRANDE
    assert C.vertex_cover_exacto(g, 3) is None and len(C.vertex_cover_exacto(g, 4)) == 4
    aprox = C.vertex_cover_2aprox(g)
    assert C.verificar_cobertura(g, len(aprox), aprox) and len(aprox) <= 2 * 4


def test_c3_reduccion_independiente():
    aristas, k = C.conjunto_independiente_a_vc(["A", "B", "C"], C.CORREDORES_C3, 2)
    assert k == 1 and C.vertex_cover_exacto(aristas, k) == {"B"}    # {A, C} independiente


def test_c3_corredor_invalido():
    with pytest.raises(ValueError):
        C.vertex_cover_exacto([("A", "A")], 1)

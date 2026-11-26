import pytest

from conftest import RAIZ
from logistpulse.grafo import (Grafo, GrafoInvalido, bfs, cargar_planta, costo_ruta,
                               dijkstra, ruta_minima, rutas_minimas)


@pytest.fixture
def planta():
    g, _ = cargar_planta(RAIZ / "data" / "planta.json")
    return g


def test_ruta_de_la_figura_es_optima(planta):
    rutas, costo = rutas_minimas(planta, "R", "D")
    assert costo == 11
    assert ["R", "B", "A", "P", "E", "D"] in rutas      # ruta resaltada en la Figura 5
    assert ["R", "B", "A", "E", "D"] in rutas           # empate con el mismo costo
    assert all(costo_ruta(planta, r) == 11 for r in rutas)


def test_desempate_reproducible(planta):
    assert ruta_minima(planta, "R", "D") == (["R", "B", "A", "E", "D"], 11)


def test_pasillo_bloqueado(planta):
    g = planta.sin(pasillos={frozenset(("A", "E"))})
    assert rutas_minimas(g, "R", "D") == ([["R", "B", "A", "P", "E", "D"]], 11)


def test_zonas_bloqueadas(planta):
    assert ruta_minima(planta.sin(zonas={"A", "C"}), "R", "D") == (["R", "B", "P", "E", "D"], 14)


def test_sin_ruta(planta):
    ruta, costo = ruta_minima(planta.sin(zonas={"E"}), "R", "D")
    assert ruta is None and costo == float("inf")


def test_limite_origen_igual_destino(planta):
    assert ruta_minima(planta, "R", "R") == (["R"], 0)


def test_bfs_menos_aristas(planta):
    assert bfs(planta, "R", "D") == ["R", "A", "E", "D"]


def test_dijkstra_distancias(planta):
    dist, _ = dijkstra(planta, "R")
    assert dist == {"R": 0, "B": 2, "A": 3, "C": 5, "P": 6, "E": 8, "D": 11}


@pytest.mark.parametrize("peso", [-1, "3", None, True])
def test_pesos_invalidos(peso):
    g = Grafo()
    g.agregar_vertice("X")
    g.agregar_vertice("Y")
    with pytest.raises(GrafoInvalido):
        g.agregar_arista("X", "Y", peso)


def test_vertice_desconocido(planta):
    with pytest.raises(GrafoInvalido):
        rutas_minimas(planta, "R", "Z")
    with pytest.raises(GrafoInvalido):
        costo_ruta(planta, ["R", "D"])          # no existe el pasillo R-D

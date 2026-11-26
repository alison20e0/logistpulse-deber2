import pytest

from conftest import RAIZ
from logistpulse.automatas import AFD, AUTOMATAS, SECUENCIAS
from logistpulse.jflap import leer_jff

CASOS = [(k, c, e) for k, lista in SECUENCIAS.items() for c, e, _ in lista]


@pytest.mark.parametrize("clave,cadena,esperado", CASOS)
def test_secuencias_modelo_python(clave, cadena, esperado):
    assert AUTOMATAS[clave].acepta(cadena) is esperado


@pytest.mark.parametrize("clave,cadena,esperado", CASOS)
def test_secuencias_archivo_jflap(clave, cadena, esperado):
    # El .jff que se abre en JFLAP da el mismo veredicto que el modelo Python.
    afd = leer_jff(RAIZ / "jflap" / f"{clave}.jff", AUTOMATAS[clave].alfabeto)
    assert afd.acepta(cadena) is esperado


@pytest.mark.parametrize("clave", list(AUTOMATAS))
def test_al_menos_dos_validas_y_dos_invalidas(clave):
    esperados = [e for _, e, _ in SECUENCIAS[clave]]
    assert esperados.count(True) >= 2 and esperados.count(False) >= 2


@pytest.mark.parametrize("clave", list(AUTOMATAS))
def test_estados_finales_sin_salida_y_todo_alcanzable(clave):
    afd = AUTOMATAS[clave]
    salidas = {q for (q, _) in afd.delta}
    assert not (afd.finales & salidas), "un estado de cierre no debe reabrir el proceso"
    alcanzados, pila = {afd.inicial}, [afd.inicial]
    while pila:
        q = pila.pop()
        for (o, _), d in afd.delta.items():
            if o == q and d not in alcanzados:
                alcanzados.add(d)
                pila.append(d)
    assert alcanzados == set(afd.estados)


def test_simbolo_fuera_del_alfabeto_se_rechaza():
    tr = AUTOMATAS["pedido"].ejecutar("cz")
    assert not tr.aceptada and "no pertenece a Σ" in tr.motivo


def test_modelo_mal_formado_lanza_error():
    with pytest.raises(ValueError):
        AFD("x", ("a",), {"s": "s"}, {("a", "s"): "b"}, "a", frozenset({"a"}))

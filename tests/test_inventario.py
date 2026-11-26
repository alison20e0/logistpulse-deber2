from datetime import date

import pytest

from logistpulse.inventario import SKU, DatoInvalido, Lote, reservar_fefo, sugerir_reposicion

HOY = date(2026, 11, 26)
LOTES = [
    Lote("L-0105", "LECHE", date(2026, 11, 25), 40),   # vencido
    Lote("L-0112", "LECHE", date(2026, 11, 28), 12),
    Lote("L-0110", "LECHE", date(2026, 11, 28), 8),    # mismo día: gana por código
    Lote("L-0120", "LECHE", date(2026, 12, 3), 0),     # sin disponible
    Lote("L-0131", "LECHE", date(2026, 12, 10), 30),
]


def test_fefo_normal_con_desempate_por_codigo():
    plan = reservar_fefo(LOTES, "LECHE", 25, HOY)
    assert plan.estado == "COMPLETO"
    assert plan.asignaciones == [("L-0110", 8), ("L-0112", 12), ("L-0131", 5)]


def test_fefo_excluye_vencidos_y_vacios():
    plan = reservar_fefo(LOTES, "LECHE", 50, HOY)
    codigos = [c for c, _ in plan.asignaciones]
    assert "L-0105" not in codigos and "L-0120" not in codigos and plan.total == 50


def test_fefo_limite_vence_hoy_es_elegible():
    plan = reservar_fefo([Lote("Y1", "Y", HOY, 5)], "Y", 5, HOY)
    assert plan.estado == "COMPLETO"


def test_fefo_parcial_y_rechazo():
    parcial = reservar_fefo(LOTES, "LECHE", 60, HOY, "parcial")
    assert parcial.estado == "PARCIAL" and parcial.pendiente == 10 and parcial.total == 50
    rech = reservar_fefo(LOTES, "LECHE", 60, HOY, "rechazar")
    assert rech.estado == "RECHAZADO" and rech.asignaciones == []


def test_fefo_sku_inexistente():
    assert reservar_fefo(LOTES, "NADA", 1, HOY).estado == "PARCIAL"


@pytest.mark.parametrize("cant", [0, -3, 2.5, "10", True])
def test_fefo_cantidad_invalida(cant):
    with pytest.raises(DatoInvalido):
        reservar_fefo(LOTES, "LECHE", cant, HOY)


def test_fefo_lote_invalido():
    with pytest.raises(DatoInvalido):
        reservar_fefo([Lote("X", "LECHE", HOY, -1)], "LECHE", 1, HOY)


def test_reposicion_ejemplo_del_enunciado():
    s = sugerir_reposicion([SKU("LECHE", 18, 10, 5, 30, 50)])[0]
    assert (s.posicion, s.cantidad) == (23, 27)


def test_reposicion_sobre_minimo_no_sugiere():
    assert sugerir_reposicion([SKU("Y", 60, 0, 10, 20, 80)])[0].cantidad == 0


def test_reposicion_limite_posicion_igual_minimo():
    assert sugerir_reposicion([SKU("Q", 5, 0, 5, 0, 25)])[0].cantidad == 25


def test_reposicion_no_duplica():
    primera = sugerir_reposicion([SKU("M", 10, 0, 2, 15, 40)])[0]
    assert primera.cantidad == 32
    segunda = sugerir_reposicion([SKU("M", 10, 0, 2, 15, 40, sugerido_pendiente=32)])[0]
    assert segunda.cantidad == 0
    con_oc = sugerir_reposicion([SKU("M", 10, 32, 2, 15, 40)])[0]   # ya hay OC abierta
    assert con_oc.cantidad == 0


@pytest.mark.parametrize("sku", [SKU("X", -1, 0, 0, 1, 2), SKU("X", 1, 0, 0, 10, 5),
                                 SKU("X", 1, 0, "2", 1, 2)])
def test_reposicion_datos_invalidos(sku):
    with pytest.raises(DatoInvalido):
        sugerir_reposicion([sku])


def test_reposicion_sku_duplicado():
    with pytest.raises(DatoInvalido):
        sugerir_reposicion([SKU("A", 1, 0, 0, 1, 2), SKU("A", 1, 0, 0, 1, 2)])

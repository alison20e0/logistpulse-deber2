"""Exporta e importa autómatas en formato JFLAP (.jff, XML, tipo 'fa').

Exportar desde el modelo Python garantiza que el archivo de JFLAP y el código
describen exactamente el mismo AFD. Importar permite volver a simular los .jff
(los que abre JFLAP) desde las pruebas automáticas.
"""
from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path

from .automatas import AFD

# Posiciones (x, y) para que el diagrama se vea ordenado al abrirlo en JFLAP.
POSICIONES = {
    "Pedido": {"Borrador": (60, 300), "Confirmado": (200, 220), "Reservado": (340, 160),
               "Preparacion": (500, 120), "Empacado": (650, 120), "Despachado": (800, 120),
               "Entregado": (950, 120), "Cancelado": (500, 330)},
    "Reserva": {"Solicitada": (60, 300), "Validada": (220, 220), "Reservada": (400, 220),
                "Consumida": (600, 90), "Liberada": (600, 220), "Expirada": (600, 350),
                "Rechazada": (220, 380)},
    "OrdenCompra": {"Borrador": (60, 300), "EnAprobacion": (220, 300), "Aprobada": (380, 200),
                    "Rechazada": (380, 400), "Enviada": (540, 200),
                    "RecepcionParcial": (700, 110), "Recibida": (860, 200)},
}


def a_jff(afd: AFD) -> str:
    raiz = ET.Element("structure")
    ET.SubElement(raiz, "type").text = "fa"
    aut = ET.SubElement(raiz, "automaton")
    ids = {q: str(i) for i, q in enumerate(afd.estados)}
    pos = POSICIONES.get(afd.nombre, {})
    for i, q in enumerate(afd.estados):
        st = ET.SubElement(aut, "state", id=ids[q], name=q)
        x, y = pos.get(q, (80 + 140 * i, 200))
        ET.SubElement(st, "x").text = f"{float(x):.1f}"
        ET.SubElement(st, "y").text = f"{float(y):.1f}"
        if q == afd.inicial:
            ET.SubElement(st, "initial")
        if q in afd.finales:
            ET.SubElement(st, "final")
    for (q, a), r in afd.delta.items():
        tr = ET.SubElement(aut, "transition")
        ET.SubElement(tr, "from").text = ids[q]
        ET.SubElement(tr, "to").text = ids[r]
        ET.SubElement(tr, "read").text = a
    ET.indent(raiz)
    cuerpo = ET.tostring(raiz, encoding="unicode")
    return ('<?xml version="1.0" encoding="UTF-8" standalone="no"?>'
            f"<!--Generado desde logistpulse/automatas.py ({afd.nombre})-->\n{cuerpo}\n")


def leer_jff(ruta: str | Path, alfabeto: dict[str, str] | None = None) -> AFD:
    arbol = ET.parse(ruta).getroot()
    if arbol.findtext("type") != "fa":
        raise ValueError("el archivo no es un autómata finito de JFLAP")
    aut = arbol.find("automaton")
    nombres, inicial, finales = {}, None, set()
    for st in aut.findall("state"):
        nombres[st.get("id")] = st.get("name")
        if st.find("initial") is not None:
            inicial = st.get("name")
        if st.find("final") is not None:
            finales.add(st.get("name"))
    delta = {}
    for tr in aut.findall("transition"):
        q, r, a = nombres[tr.findtext("from")], nombres[tr.findtext("to")], tr.findtext("read") or ""
        if len(a) != 1:
            raise ValueError("solo se admiten transiciones de un símbolo (AFD)")
        if (q, a) in delta:
            raise ValueError(f"no determinista en ({q}, {a})")
        delta[(q, a)] = r
    simbolos = {a for (_, a) in delta}
    return AFD(nombre=Path(ruta).stem, estados=tuple(nombres.values()),
               alfabeto=alfabeto or {a: a for a in simbolos}, delta=delta,
               inicial=inicial, finales=frozenset(finales))

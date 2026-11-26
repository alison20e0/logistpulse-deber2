"""Fase C · Selección FEFO y regla de reposición (punto de pedido)."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date


class DatoInvalido(ValueError):
    pass


# ------------------------------------------------------------------ FEFO ---
@dataclass(frozen=True)
class Lote:
    codigo: str
    sku: str
    vencimiento: date
    disponible: int


@dataclass
class PlanFEFO:
    asignaciones: list[tuple[str, int]]   # (código de lote, cantidad tomada)
    pendiente: int                        # cantidad que no se pudo cubrir
    estado: str                           # COMPLETO | PARCIAL | RECHAZADO

    @property
    def total(self) -> int:
        return sum(c for _, c in self.asignaciones)


def _validar_lote(l: Lote) -> None:
    if not l.codigo:
        raise DatoInvalido("lote sin código")
    if not isinstance(l.vencimiento, date):
        raise DatoInvalido(f"vencimiento inválido en {l.codigo}")
    if not isinstance(l.disponible, int) or l.disponible < 0:
        raise DatoInvalido(f"disponible inválido en {l.codigo}: {l.disponible!r}")


def reservar_fefo(lotes: list[Lote], sku: str, cantidad: int, hoy: date,
                  politica: str = "parcial") -> PlanFEFO:
    """First-Expired-First-Out.

    1. Candidatos: lotes del SKU, NO vencidos (vencimiento >= hoy) y con disponible > 0.
       (Un lote que vence hoy aún se puede despachar hoy.)
    2. Ordenar por (vencimiento ascendente, código ascendente) -> desempate reproducible.
    3. Recorrer tomando min(pendiente, disponible) hasta cubrir la cantidad.

    Política si no alcanza: 'parcial' devuelve el plan parcial y lo pendiente
    (queda a la espera de reposición); 'rechazar' no reserva nada.

    Terminación: el recorrido avanza un lote por iteración sobre una lista finita
    y además se detiene cuando pendiente llega a 0.
    Complejidad: filtrar O(L), ordenar O(L log L), recorrer O(L) -> O(L log L)
    tiempo; O(L) espacio para la lista de candidatos y el plan.
    """
    if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
        raise DatoInvalido(f"cantidad pedida inválida: {cantidad!r}")
    if politica not in ("parcial", "rechazar"):
        raise DatoInvalido(f"política desconocida: {politica}")
    for l in lotes:
        _validar_lote(l)
    candidatos = [l for l in lotes if l.sku == sku and l.vencimiento >= hoy and l.disponible > 0]
    candidatos.sort(key=lambda l: (l.vencimiento, l.codigo))
    plan, pendiente = [], cantidad
    for l in candidatos:
        if pendiente == 0:
            break
        tomar = min(pendiente, l.disponible)
        plan.append((l.codigo, tomar))
        pendiente -= tomar
    if pendiente == 0:
        return PlanFEFO(plan, 0, "COMPLETO")
    if politica == "rechazar":
        return PlanFEFO([], cantidad, "RECHAZADO")
    return PlanFEFO(plan, pendiente, "PARCIAL")


# ------------------------------------------------------------ Reposición ---
@dataclass(frozen=True)
class SKU:
    codigo: str
    disponible: int
    en_orden: int          # cantidad en órdenes de compra ABIERTAS (Aprobada/Enviada/Parcial)
    reservado: int
    minimo: int
    objetivo: int
    sugerido_pendiente: int = 0   # sugerencias ya emitidas que aún no son OC


@dataclass(frozen=True)
class Sugerencia:
    sku: str
    posicion: int
    cantidad: int


def _validar_sku(s: SKU) -> None:
    for campo in ("disponible", "en_orden", "reservado", "minimo", "objetivo", "sugerido_pendiente"):
        v = getattr(s, campo)
        if not isinstance(v, int) or isinstance(v, bool) or v < 0:
            raise DatoInvalido(f"{s.codigo}: {campo} inválido ({v!r})")
    if s.objetivo < s.minimo:
        raise DatoInvalido(f"{s.codigo}: objetivo ({s.objetivo}) menor que mínimo ({s.minimo})")


def posicion(s: SKU) -> int:
    # Lo ya pedido (OC abiertas) y lo ya sugerido cuentan como inventario futuro:
    # así una segunda corrida NO vuelve a sugerir lo mismo (evita duplicados).
    return s.disponible + s.en_orden + s.sugerido_pendiente - s.reservado


def sugerir_reposicion(skus: list[SKU]) -> list[Sugerencia]:
    """posición = disponible + en_orden − reservado (+ sugerido pendiente).
    Si posición ≤ mínimo -> max(0, objetivo − posición); si no -> 0.

    Terminación: un recorrido sobre P SKUs, O(1) por SKU.
    Complejidad: O(P) tiempo; O(1) espacio extra por SKU, O(P) para la salida.
    """
    vistos = set()
    salida = []
    for s in skus:
        _validar_sku(s)
        if s.codigo in vistos:
            raise DatoInvalido(f"SKU duplicado en la corrida: {s.codigo}")
        vistos.add(s.codigo)
        pos = posicion(s)
        cant = max(0, s.objetivo - pos) if pos <= s.minimo else 0
        salida.append(Sugerencia(s.codigo, pos, cant))
    return salida

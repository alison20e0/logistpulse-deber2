"""Fase A · Autómatas finitos deterministas (AFD) de LOGISTPULSE.

Cada proceso se define formalmente como M = (Q, Σ, δ, q0, F):
  Q  : estados del ciclo de vida
  Σ  : eventos (un símbolo de un carácter, para poder escribir la misma
       cadena en JFLAP -> Input -> Multiple Run)
  δ  : función de transición PARCIAL. Toda pareja (estado, evento) que no
       aparece en δ va a un estado sumidero implícito q_err (no final), que
       es la convención de JFLAP: si no hay transición, la cadena se rechaza.
  q0 : estado inicial
  F  : estados finales = cierres legítimos del ciclo de vida.

Criterio de aceptación (igual para los tres): una secuencia de eventos se
ACEPTA si es un historial completo y legal, es decir, cada evento está
permitido en el estado en que ocurre y el proceso termina en un estado de
cierre (F). Se RECHAZA si usa un evento no permitido (transición imposible)
o si termina en un estado intermedio (proceso incompleto).
"""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class AFD:
    nombre: str
    estados: tuple[str, ...]
    alfabeto: dict[str, str]                 # símbolo -> nombre del evento
    delta: dict[tuple[str, str], str]        # (estado, símbolo) -> estado
    inicial: str
    finales: frozenset[str]
    descripcion_finales: dict[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        # Validación estructural del modelo (detecta errores de modelado).
        if self.inicial not in self.estados:
            raise ValueError("q0 no pertenece a Q")
        if not self.finales <= set(self.estados):
            raise ValueError("F no es subconjunto de Q")
        for (q, a), r in self.delta.items():
            if q not in self.estados or r not in self.estados:
                raise ValueError(f"transición con estado desconocido: {(q, a, r)}")
            if a not in self.alfabeto:
                raise ValueError(f"símbolo fuera de Σ: {a!r}")

    def ejecutar(self, cadena: str) -> "Traza":
        """Simula el AFD. Tiempo O(|w|), espacio O(|w|) por la traza."""
        estado = self.inicial
        recorrido = [estado]
        for i, simbolo in enumerate(cadena):
            if simbolo not in self.alfabeto:
                return Traza(False, recorrido, f"símbolo '{simbolo}' no pertenece a Σ (posición {i})")
            siguiente = self.delta.get((estado, simbolo))
            if siguiente is None:
                evento = self.alfabeto[simbolo]
                return Traza(False, recorrido,
                             f"δ({estado}, {simbolo}={evento}) no definida -> q_err (posición {i})")
            estado = siguiente
            recorrido.append(estado)
        if estado in self.finales:
            return Traza(True, recorrido, f"termina en estado final {estado}")
        return Traza(False, recorrido, f"termina en {estado}, que no es final (proceso incompleto)")

    def acepta(self, cadena: str) -> bool:
        return self.ejecutar(cadena).aceptada

    def eventos(self, cadena: str) -> list[str]:
        return [self.alfabeto.get(s, f"?{s}") for s in cadena]


@dataclass(frozen=True)
class Traza:
    aceptada: bool
    estados: list[str]
    motivo: str


# ---------------------------------------------------------------- Pedido ---
PEDIDO = AFD(
    nombre="Pedido",
    estados=("Borrador", "Confirmado", "Reservado", "Preparacion", "Empacado",
             "Despachado", "Entregado", "Cancelado"),
    alfabeto={"c": "confirmar", "r": "reservar", "p": "iniciar_picking",
              "e": "empacar", "d": "despachar", "t": "entregar",
              "x": "cancelar", "l": "liberar_reserva"},
    delta={
        ("Borrador", "c"): "Confirmado",
        ("Borrador", "x"): "Cancelado",
        ("Confirmado", "r"): "Reservado",
        ("Confirmado", "x"): "Cancelado",
        ("Reservado", "p"): "Preparacion",
        ("Reservado", "l"): "Cancelado",     # liberar la reserva y cancelar
        ("Reservado", "x"): "Cancelado",
        ("Preparacion", "e"): "Empacado",
        ("Empacado", "d"): "Despachado",
        ("Despachado", "t"): "Entregado",
    },
    inicial="Borrador",
    finales=frozenset({"Entregado", "Cancelado"}),
    descripcion_finales={
        "Entregado": "cierre exitoso: el cliente recibió el pedido",
        "Cancelado": "cierre legítimo sin entrega; no tiene transiciones de salida",
    },
)

# --------------------------------------------------------------- Reserva ---
RESERVA = AFD(
    nombre="Reserva",
    estados=("Solicitada", "Validada", "Reservada", "Consumida", "Liberada",
             "Expirada", "Rechazada"),
    alfabeto={"v": "validar", "s": "sin_stock", "c": "confirmar",
              "p": "picking_consumir", "x": "cancelar", "e": "vence_plazo"},
    delta={
        ("Solicitada", "v"): "Validada",
        ("Solicitada", "s"): "Rechazada",
        ("Validada", "c"): "Reservada",
        ("Reservada", "p"): "Consumida",
        ("Reservada", "x"): "Liberada",
        ("Reservada", "e"): "Expirada",
    },
    inicial="Solicitada",
    finales=frozenset({"Consumida", "Liberada", "Expirada", "Rechazada"}),
    descripcion_finales={
        "Consumida": "el stock reservado salió en picking",
        "Liberada": "la reserva se canceló y el stock vuelve a estar disponible",
        "Expirada": "venció el plazo y el stock se libera automáticamente",
        "Rechazada": "no había stock; la solicitud se cierra",
    },
)

# --------------------------------------------------------- Orden compra ---
ORDEN_COMPRA = AFD(
    nombre="OrdenCompra",
    estados=("Borrador", "EnAprobacion", "Aprobada", "Rechazada", "Enviada",
             "RecepcionParcial", "Recibida"),
    alfabeto={"s": "solicitar_aprobacion", "a": "aprobar", "r": "rechazar",
              "e": "emitir_orden", "p": "recibir_parte",
              "c": "completar_recepcion", "t": "recibir_completa"},
    delta={
        ("Borrador", "s"): "EnAprobacion",
        ("EnAprobacion", "a"): "Aprobada",
        ("EnAprobacion", "r"): "Rechazada",
        ("Aprobada", "e"): "Enviada",
        ("Enviada", "p"): "RecepcionParcial",
        ("Enviada", "t"): "Recibida",
        ("RecepcionParcial", "p"): "RecepcionParcial",   # varias entregas parciales
        ("RecepcionParcial", "c"): "Recibida",
    },
    inicial="Borrador",
    finales=frozenset({"Recibida", "Rechazada"}),
    descripcion_finales={
        "Recibida": "la mercadería llegó completa",
        "Rechazada": "la OC no fue aprobada; un estado rechazado no habilita emisión",
    },
)

AUTOMATAS = {"pedido": PEDIDO, "reserva": RESERVA, "orden_compra": ORDEN_COMPRA}

# Secuencias de prueba: (cadena, ¿se espera aceptación?, explicación).
SECUENCIAS = {
    "pedido": [
        ("crpedt", True, "flujo completo Borrador→…→Entregado (secuencia del enunciado)"),
        ("crl", True, "se reserva y luego se libera la reserva: cierre en Cancelado"),
        ("cx", True, "se confirma y se cancela antes de reservar"),
        ("x", True, "borrador cancelado"),
        ("d", False, "Borrador→Despachado: δ(Borrador,d) no existe (secuencia inválida del enunciado)"),
        ("crped", False, "despachado pero no entregado: termina en estado no final"),
        ("crpx", False, "cancelar durante Preparación no está permitido en el modelo"),
        ("xc", False, "Cancelado no tiene transiciones de salida"),
        ("cp", False, "picking sin reserva previa"),
        ("", False, "cadena vacía: el pedido queda en Borrador"),
    ],
    "reserva": [
        ("vcp", True, "Solicitada→Validada→Reservada→Consumida (secuencia del enunciado)"),
        ("vcx", True, "reserva cancelada: Liberada"),
        ("vce", True, "vence el plazo: Expirada"),
        ("s", True, "sin stock: Rechazada"),
        ("vp", False, "consumir una reserva que nunca fue confirmada"),
        ("p", False, "consumir sin validar ni confirmar"),
        ("scp", False, "Rechazada es terminal: no puede confirmarse"),
        ("vcpx", False, "no se puede cancelar una reserva ya consumida"),
        ("vc", False, "queda en Reservada: proceso incompleto"),
    ],
    "orden_compra": [
        ("saet", True, "aprobada, emitida y recibida completa"),
        ("saepc", True, "recepción parcial y luego completada"),
        ("saeppc", True, "dos entregas parciales y cierre"),
        ("sr", True, "rechazada en aprobación"),
        ("sre", False, "Rechazada→Enviada (secuencia inválida del enunciado)"),
        ("se", False, "emitir sin aprobar"),
        ("saec", False, "completar recepción sin recepción parcial previa"),
        ("saept", False, "desde Recepción parcial se cierra con 'completar', no con 'recibir completa'"),
        ("sa", False, "aprobada pero no emitida: incompleto"),
    ],
}

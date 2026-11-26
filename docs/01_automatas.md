# 1. Fase A · Autómatas de pedidos, reservas y órdenes de compra

## 1.1 Criterio común de modelado

Cada proceso es un **AFD** M = (Q, Σ, δ, q₀, F). Usamos un símbolo de un carácter por evento, así la misma cadena sirve en JFLAP (*Input → Multiple Run*) y en Python.

- **δ es parcial.** Si un par (estado, evento) no aparece en la tabla, el autómata pasa a un estado sumidero implícito q_err, que no es final. Es la convención de JFLAP: si no hay transición, la cadena se rechaza. Así representamos las **transiciones imposibles**, por ejemplo despachar un pedido en Borrador o consumir una reserva que no fue confirmada.
- **F = cierres legítimos del ciclo de vida.** Se acepta una cadena cuando es un **historial completo y legal**: cada evento estaba permitido en el estado en que ocurrió y el proceso terminó en un estado de cierre. Hay dos motivos de rechazo: (a) un evento ilegal, o (b) un historial incompleto que se queda en un estado intermedio.
- Ningún estado de F tiene transiciones de salida: un proceso cerrado no se reabre. Además, todo estado de Q es alcanzable desde q₀. Ambas propiedades se comprueban en `tests/test_automatas.py`.

> **Decisión sobre *Cancelado*.** En la Figura 2 del enunciado, *Cancelado* aparece en rojo y sin doble círculo. Lo tratamos como **estado final**, por coherencia con la Figura 3 (donde *Rechazada*, *Liberada* y *Expirada* sí son finales) y porque, si F = {Entregado}, el lenguaje tendría una sola cadena aceptada y el enunciado pide al menos dos válidas. El color indica el *resultado* (cumplido o no cumplido), no la *legalidad* del historial. Si el docente quiere F = {Entregado}, basta con quitar la marca *final* de Cancelado en `pedido.jff`. En ese caso `crl`, `cx` y `x` pasan a rechazarse.

Archivos: `jflap/pedido.jff`, `jflap/reserva.jff`, `jflap/orden_compra.jff` (se generan desde `logistpulse/automatas.py` con `scripts/generar_jflap.py`). Las cadenas de prueba están en `jflap/pruebas_*.txt` y los diagramas en `diagramas/automata_*.png`.

## 1.2 Autómata del pedido

- **Q** = {Borrador, Confirmado, Reservado, Preparación, Empacado, Despachado, Entregado, Cancelado}
- **Σ** = {c = confirmar, r = reservar, p = iniciar_picking, e = empacar, d = despachar, t = entregar, x = cancelar, l = liberar_reserva}
- **q₀** = Borrador · **F** = {Entregado, Cancelado}

| δ | c | r | p | e | d | t | x | l |
|---|---|---|---|---|---|---|---|---|
| Borrador | Confirmado | – | – | – | – | – | Cancelado | – |
| Confirmado | – | Reservado | – | – | – | – | Cancelado | – |
| Reservado | – | – | Preparación | – | – | – | Cancelado | Cancelado |
| Preparación | – | – | – | Empacado | – | – | – | – |
| Empacado | – | – | – | – | Despachado | – | – | – |
| Despachado | – | – | – | – | – | Entregado | – | – |
| Entregado* | – | – | – | – | – | – | – | – |
| Cancelado* | – | – | – | – | – | – | – | – |

(– = va a q_err; * = estado final)

![Autómata del pedido](../diagramas/automata_pedido.png)

| Cadena | Eventos | Resultado | Transición que decide |
|---|---|---|---|
| `crpedt` | confirmar, reservar, picking, empacar, despachar, entregar | **Acepta** | δ(Despachado, t) = Entregado ∈ F |
| `crl` | confirmar, reservar, liberar | **Acepta** | δ(Reservado, l) = Cancelado ∈ F |
| `cx` | confirmar, cancelar | **Acepta** | δ(Confirmado, x) = Cancelado ∈ F |
| `x` | cancelar | **Acepta** | δ(Borrador, x) = Cancelado ∈ F |
| `d` | despachar | Rechaza | δ(Borrador, d) indefinida: no se despacha sin confirmar, reservar, preparar y empacar |
| `crped` | … despachar | Rechaza | termina en Despachado ∉ F (falta la entrega) |
| `crpx` | … cancelar en Preparación | Rechaza | δ(Preparación, x) indefinida: con el picking iniciado ya no se cancela |
| `xc` | cancelar, confirmar | Rechaza | δ(Cancelado, c) indefinida: un cierre no se reabre |
| `cp` | confirmar, picking | Rechaza | δ(Confirmado, p) indefinida: picking sin reserva |
| λ | (vacía) | Rechaza | queda en Borrador ∉ F |

## 1.3 Autómata de la reserva de inventario

- **Q** = {Solicitada, Validada, Reservada, Consumida, Liberada, Expirada, Rechazada}
- **Σ** = {v = validar, s = sin_stock, c = confirmar, p = picking_consumir, x = cancelar, e = vence_plazo}
- **q₀** = Solicitada · **F** = {Consumida, Liberada, Expirada, Rechazada}

| δ | v | s | c | p | x | e |
|---|---|---|---|---|---|---|
| Solicitada | Validada | Rechazada | – | – | – | – |
| Validada | – | – | Reservada | – | – | – |
| Reservada | – | – | – | Consumida | Liberada | Expirada |
| Consumida*, Liberada*, Expirada*, Rechazada* | – | – | – | – | – | – |

![Autómata de la reserva](../diagramas/automata_reserva.png)

| Cadena | Resultado | Justificación |
|---|---|---|
| `vcp` | **Acepta** | Solicitada → Validada → Reservada → Consumida (secuencia del enunciado) |
| `vcx` | **Acepta** | la reserva se cancela y el stock se libera |
| `vce` | **Acepta** | vence el plazo: Expirada |
| `s` | **Acepta** | sin stock: Rechazada |
| `vp` | Rechaza | δ(Validada, p) indefinida: **consumir una reserva que nunca fue confirmada** |
| `p` | Rechaza | δ(Solicitada, p) indefinida |
| `scp` | Rechaza | δ(Rechazada, c) indefinida |
| `vcpx` | Rechaza | δ(Consumida, x) indefinida: una reserva consumida ya no se cancela |
| `vc` | Rechaza | termina en Reservada ∉ F |

## 1.4 Autómata de la orden de compra

- **Q** = {Borrador, EnAprobación, Aprobada, Rechazada, Enviada, RecepciónParcial, Recibida}
- **Σ** = {s = solicitar_aprobación, a = aprobar, r = rechazar, e = emitir_orden, p = recibir_parte, c = completar_recepción, t = recibir_completa}
- **q₀** = Borrador · **F** = {Recibida, Rechazada}

| δ | s | a | r | e | p | c | t |
|---|---|---|---|---|---|---|---|
| Borrador | EnAprobación | – | – | – | – | – | – |
| EnAprobación | – | Aprobada | Rechazada | – | – | – | – |
| Aprobada | – | – | – | Enviada | – | – | – |
| Enviada | – | – | – | – | RecepciónParcial | – | Recibida |
| RecepciónParcial | – | – | – | – | RecepciónParcial | Recibida | – |
| Recibida*, Rechazada* | – | – | – | – | – | – | – |

El lazo `p` en RecepciónParcial modela **varias entregas parciales**. Por eso el lenguaje es infinito: `saep⁺c`.

![Autómata de la orden de compra](../diagramas/automata_orden_compra.png)

| Cadena | Resultado | Justificación |
|---|---|---|
| `saet` | **Acepta** | aprobada, emitida y recibida completa |
| `saepc` | **Acepta** | una recepción parcial y luego se completa |
| `saeppc` | **Acepta** | dos parciales (usa el lazo) y cierre |
| `sr` | **Acepta** | rechazada en aprobación |
| `sre` | Rechaza | δ(Rechazada, e) indefinida: **un estado final rechazado no habilita la emisión** (secuencia del enunciado) |
| `se` | Rechaza | δ(EnAprobación, e) indefinida: emitir sin aprobar |
| `saec` | Rechaza | δ(Enviada, c) indefinida |
| `saept` | Rechaza | δ(RecepciónParcial, t) indefinida |
| `sa` | Rechaza | termina en Aprobada ∉ F |

## 1.5 Cómo se probaron las secuencias

1. **JFLAP:** abrir cada `.jff` → *Input → Multiple Run* → pegar la primera columna de `jflap/pruebas_*.txt` (la cadena vacía se ingresa dejando la fila en blanco). JFLAP marca *Accept/Reject*. **Adjunten la captura de pantalla de esa ventana en `diagramas/capturas_jflap/`**.
2. **Automático:** `pytest tests/test_automatas.py` simula las mismas cadenas sobre el modelo Python **y también sobre los archivos `.jff`**, que se leen con `logistpulse/jflap.py`. Así se garantiza que el archivo de JFLAP y el modelo son el mismo autómata. Resultado: las 28 secuencias dan el veredicto esperado (ver `docs/salidas_observadas.txt`).
3. Complejidad de la simulación: O(|w|) en tiempo y O(1) en espacio (más O(|w|) si se guarda la traza). Siempre termina porque consume un símbolo por paso.

"""Ejecuta todos los modelos y casos y guarda la salida observada en
docs/salidas_observadas.txt. Uso: python scripts/ejecutar_todo.py"""
import io
import json
import sys
from contextlib import redirect_stdout
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from logistpulse.automatas import AUTOMATAS, SECUENCIAS  # noqa: E402
from logistpulse.grafo import bfs, cargar_planta, formatear_ruta, rutas_minimas  # noqa: E402
from logistpulse.inventario import SKU, Lote, reservar_fefo, sugerir_reposicion  # noqa: E402
from logistpulse.casos import grupo_np as np_, grupo_npc as npc, grupo_p as p  # noqa: E402


def titulo(t):
    print("\n" + "=" * 72 + f"\n{t}\n" + "=" * 72)


def main():
    titulo("FASE A · AUTÓMATAS")
    for clave, afd in AUTOMATAS.items():
        print(f"\n[{afd.nombre}] q0={afd.inicial}  F={sorted(afd.finales)}")
        for cad, esperado, motivo in SECUENCIAS[clave]:
            tr = afd.ejecutar(cad)
            ok = "OK " if tr.aceptada == esperado else "FALLA"
            print(f"  {ok} {cad or 'λ':8} -> {'ACEPTA ' if tr.aceptada else 'RECHAZA'} | "
                  f"{' → '.join(tr.estados)} | {tr.motivo}")

    titulo("FASE B · PLANTA Y RUTA DEL AMR (Dijkstra)")
    g, datos = cargar_planta(RAIZ / "data" / "planta.json")
    print(f"|V|={g.V} |E|={g.E} dirigido={g.dirigido} origen=R destino=D")
    for esc in datos["escenarios"]:
        zonas = set(esc["zonas_bloqueadas"])
        pas = {frozenset(x) for x in esc["pasillos_bloqueados"]}
        h = g.sin(zonas, pas)
        rutas, costo = rutas_minimas(h, "R", "D")
        print(f"\n{esc['id']} {esc['nombre']} (bloqueos: zonas={sorted(zonas)}, pasillos={[tuple(x) for x in esc['pasillos_bloqueados']]})")
        if not rutas:
            print("  sin ruta: dist[D] = ∞")
        for r in rutas:
            print("  ruta mínima:", formatear_ruta(r, costo))
    print("\nBFS (menos pasillos, sin pesos):", " → ".join(bfs(g, "R", "D")))

    titulo("FASE C · FEFO Y REPOSICIÓN")
    dl = json.loads((RAIZ / "data" / "lotes.json").read_text(encoding="utf-8"))
    hoy = date.fromisoformat(dl["hoy"])
    lotes = [Lote(x["codigo"], x["sku"], date.fromisoformat(x["vencimiento"]), x["disponible"]) for x in dl["lotes"]]
    for cant, pol in ((25, "parcial"), (60, "parcial"), (60, "rechazar")):
        plan = reservar_fefo(lotes, "LECHE-1L", cant, hoy, pol)
        print(f"FEFO LECHE-1L pedido={cant} política={pol}: {plan.estado} plan={plan.asignaciones} pendiente={plan.pendiente}")
    ds = json.loads((RAIZ / "data" / "skus.json").read_text(encoding="utf-8"))
    for s in sugerir_reposicion([SKU(**x) for x in ds["skus"]]):
        print(f"Reposición {s.sku:11} posición={s.posicion:3} sugerencia={s.cantidad}")

    titulo("FASE D · DIEZ CORREOS")
    ady = p.construir_adyacencia(p.RED_P1)
    print("P1 Durán→Norte:", p.alcanzable(ady, "Durán", "Norte"))
    print("P1 Quito→Sur  :", p.alcanzable(ady, "Quito", "Sur"))
    sin_tramo = p.construir_adyacencia([e for e in p.RED_P1 if e != ("Quito", "Norte")])
    print("P1 Durán→Norte con Quito–Norte cerrado:", p.alcanzable(sin_tramo, "Durán", "Norte"))
    rutas, c = p.ruta_menor_tiempo()
    print(f"P2 tiempo mínimo Quito→Guayaquil = {c} h; rutas óptimas: {rutas}")
    val, flujo, reg, corte = p.edmonds_karp(p.CAP_P3, "Planta", "Clientes")
    print(f"P3 flujo máximo = {val} camiones/día")
    for camino, cuello, acum in reg:
        print(f"   aumento por {' → '.join(camino)} (+{cuello}) acumulado={acum}")
    print("   flujo por tramo:", flujo)
    print("   corte mínimo (certifica optimalidad):", corte, "capacidad =", sum(x[2] for x in corte))
    piso = np_.buscar_isomorfismo(np_.RED_A, np_.RED_B)
    print("N1 isomorfismo A≅B:", piso, "verificado:", np_.verificar_isomorfismo(np_.RED_A, np_.RED_B, piso))
    d = np_.buscar_factor(91, 10)
    print("N2 factor de 91 en [2,10]:", d, "verificado:", np_.verificar_factor(91, 10, d),
          "| N=97,B=10 ->", np_.buscar_factor(97, 10))
    x = np_.buscar_log_discreto(23, 5, 8, 10)
    print("N3 5^x ≡ 8 (mod 23), x≤10:", x, "verificado:", np_.verificar_log_discreto(23, 5, 8, 10, x),
          "| con B=5 ->", np_.buscar_log_discreto(23, 5, 8, 5))
    a = np_.buscar_automorfismo(np_.TRIANGULO)
    print("N4 triángulo:", a, "verificado:", np_.verificar_automorfismo(np_.TRIANGULO, a),
          "| grafo asimétrico 6 vértices ->", np_.buscar_automorfismo(np_.ASIMETRICO_6))
    asig, nodos = npc.dpll(npc.CLAUSULAS_C1, 5)
    print("C1 DPLL:", {npc.VARIABLES_C1[k]: v for k, v in sorted(asig.items())},
          f"nodos={nodos} verificado:", npc.verificar_sat(npc.CLAUSULAS_C1, asig))
    print("C1 variante con restricciones extra:", npc.dpll(npc.CLAUSULAS_C1_INSAT, 5)[0], "(insatisfacible)")
    r, c = npc.tsp_decision(npc.DIST_C2, npc.LIMITE_C2)
    print(f"C2 L=20: recorrido {[npc.NOMBRES_C2[i] for i in r]} costo={c} verificado:",
          npc.verificar_tsp(npc.DIST_C2, npc.LIMITE_C2, r))
    opt = npc.tsp_optimo(npc.DIST_C2_6)
    nn = npc.tsp_vecino_mas_cercano(npc.DIST_C2_6)
    print(f"C2 6 centros: Held–Karp óptimo {opt}; vecino más cercano {nn}; "
          f"¿≤28? exacto={npc.tsp_decision(npc.DIST_C2_6, 28) is not None} heurística={nn[1] <= 28}")
    S = npc.vertex_cover_exacto(npc.CORREDORES_C3, npc.K_C3)
    print("C3 k=1:", S, "verificado:", npc.verificar_cobertura(npc.CORREDORES_C3, 1, S))
    print("C3 grande k=4:", sorted(npc.vertex_cover_exacto(npc.CORREDORES_C3_GRANDE, 4)),
          "| k=3:", npc.vertex_cover_exacto(npc.CORREDORES_C3_GRANDE, 3),
          "| 2-aprox:", sorted(npc.vertex_cover_2aprox(npc.CORREDORES_C3_GRANDE)))


if __name__ == "__main__":
    buf = io.StringIO()
    with redirect_stdout(buf):
        main()
    texto = buf.getvalue()
    print(texto)
    (RAIZ / "docs" / "salidas_observadas.txt").write_text(texto, encoding="utf-8")

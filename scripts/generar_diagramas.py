"""Genera diagramas (Graphviz) de los autómatas y del grafo de planta con la ruta."""
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
from logistpulse.automatas import AUTOMATAS  # noqa: E402
from logistpulse.grafo import cargar_planta, rutas_minimas  # noqa: E402

OUT = RAIZ / "diagramas"
OUT.mkdir(exist_ok=True)


def render(nombre, dot):
    (OUT / f"{nombre}.dot").write_text(dot, encoding="utf-8")
    for fmt in ("png", "svg"):
        subprocess.run(["dot", f"-T{fmt}", "-Gdpi=150", "-o", str(OUT / f"{nombre}.{fmt}")],
                       input=dot.encode(), check=True)
    print("diagrama", nombre)


for clave, afd in AUTOMATAS.items():
    l = ['digraph G { rankdir=LR; fontname="Helvetica"; node [fontname="Helvetica" style=filled fillcolor="#eef4fc" color="#2f5d8a"]; edge [fontname="Helvetica" fontsize=10 color="#4a5d75"];',
         f'labelloc=t; label="AFD · {afd.nombre}  (F = {{{", ".join(sorted(afd.finales))}}})";',
         'inicio [shape=point width=0.15];', f'inicio -> "{afd.inicial}";']
    for q in afd.estados:
        forma = "doublecircle" if q in afd.finales else "ellipse"
        color = ',fillcolor="#e5f4ea"' if q in afd.finales else ""
        l.append(f'"{q}" [shape={forma}{color}];')
    agrupadas = {}
    for (q, a), r in afd.delta.items():
        agrupadas.setdefault((q, r), []).append(f"{a}:{afd.alfabeto[a]}")
    for (q, r), et in agrupadas.items():
        etiqueta = " / ".join(et)
        l.append(f'"{q}" -> "{r}" [label="{etiqueta}"];')
    l.append("}")
    render(f"automata_{clave}", "\n".join(l))

g, datos = cargar_planta(RAIZ / "data" / "planta.json")
rutas, costo = rutas_minimas(g, "R", "D")
usadas = {frozenset(p) for r in rutas for p in zip(r, r[1:])}
l = ['graph P { layout=neato; overlap=false; splines=true; fontname="Helvetica"; node [shape=box style="rounded,filled" fillcolor="#eef4fc" fontname="Helvetica"]; edge [fontname="Helvetica"];',
     f'labelloc=t; label="Planta LOGISTPULSE · rutas mínimas R→D = {costo:g} m (2 empatadas)";']
pos = {"R": (0, 1), "A": (2, 2), "B": (2, 0), "P": (4, 1), "C": (4, -1), "E": (6, 1), "D": (8, 1)}
for v, n in datos["vertices"].items():
    extra = ',fillcolor="#e5f4ea"' if v in ("R", "D") else ""
    l.append(f'{v} [label="{v}\\n{n}" pos="{pos[v][0]},{pos[v][1]}!"{extra}];')
for u, v, w in datos["aristas"]:
    st = 'color="#1f5fd1" penwidth=3' if frozenset((u, v)) in usadas else 'color="#9aa8b8"'
    l.append(f'{u} -- {v} [label="{w}" {st}];')
l.append("}")
render("planta_ruta", "\n".join(l))

"""Genera jflap/*.jff y jflap/pruebas_*.txt (entradas para Input > Multiple Run)."""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
from logistpulse.automatas import AUTOMATAS, SECUENCIAS  # noqa: E402
from logistpulse.jflap import a_jff  # noqa: E402

salida = RAIZ / "jflap"
salida.mkdir(exist_ok=True)
for clave, afd in AUTOMATAS.items():
    (salida / f"{clave}.jff").write_text(a_jff(afd), encoding="utf-8")
    lineas = [f"# {afd.nombre}: cadena | esperado | motivo  (alfabeto: "
              + ", ".join(f"{k}={v}" for k, v in afd.alfabeto.items()) + ")"]
    for cad, esp, motivo in SECUENCIAS[clave]:
        lineas.append(f"{cad or 'λ'} | {'ACEPTA' if esp else 'RECHAZA'} | {motivo}")
    (salida / f"pruebas_{clave}.txt").write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print("escrito", f"jflap/{clave}.jff")

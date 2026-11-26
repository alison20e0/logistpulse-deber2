"""Los programas autocontenidos que se pegan en el simulador se ejecutan sin errores
(cada uno trae sus propias aserciones de casos normales, límite e inválidos)."""
import subprocess
import sys

import pytest

from conftest import RAIZ

SCRIPTS = sorted((RAIZ / "simulador").glob("*.py"))


@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: p.name)
def test_script_simulador(script):
    r = subprocess.run([sys.executable, "-I", str(script)], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr

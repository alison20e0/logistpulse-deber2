#!/bin/sh
# Regenera entrega/Informe_Deber2_LOGISTPULSE.{docx,pdf} desde docs/
set -e
cd "$(dirname "$0")"
cp ../docs/01_automatas.md 01.md
cp ../docs/02_grafo_rutas.md ../docs/03_fefo_reposicion.md ../docs/05_decidibilidad_parada.md .
grep -v '06_respuestas_simulador' ../docs/04_fichas_correos.md > 04_fichas_correos.md
pandoc 00_portada.md 01.md 02_grafo_rutas.md 03_fefo_reposicion.md 04_fichas_correos.md 05_decidibilidad_parada.md 99_conclusiones.md \
  --resource-path=.:../docs -o ../entrega/Informe_Deber2_LOGISTPULSE.docx
python3 postproc.py ../entrega/Informe_Deber2_LOGISTPULSE.docx
cd ../entrega && soffice --headless --convert-to pdf Informe_Deber2_LOGISTPULSE.docx >/dev/null

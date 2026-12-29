#!/bin/sh
# Regenera los 8 archivos (ES/EN, diseño y ATS, PDF y Word) a partir de datos.py.
# Requiere Google Chrome y: python3 -m venv venv && venv/bin/pip install -r requirements.txt
set -e
cd "$(dirname "$0")"
mkdir -p out
PY=python3; [ -x venv/bin/python ] && PY=venv/bin/python
$PY gen_pdf.py
$PY gen_docx.py
for l in es en; do
  L=$(echo $l | tr a-z A-Z)
  for ext in pdf docx; do
    cp out/$l.$ext ../$l/Hector_Fretes_CV_$L.$ext
    cp out/${l}_ATS.$ext ../$l/Hector_Fretes_CV_${L}_ATS.$ext
  done
done
echo "Listo: es/ y en/ actualizados"

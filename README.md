# Héctor Esteban Fretes — CV

**Senior Full-Stack Developer · Java · React · React Native**

19 años desarrollando software para banca y servicios (Banco Comafi, Gire, IBM/HSBC, Banco Patagonia), además de proyectos propios en React, React Native y Supabase.

| | Español | English |
|---|---|---|
| CV (diseño) | [PDF](es/Hector_Fretes_CV_ES.pdf) · [Word](es/Hector_Fretes_CV_ES.docx) | [PDF](en/Hector_Fretes_CV_EN.pdf) · [Word](en/Hector_Fretes_CV_EN.docx) |
| CV (ATS, texto plano) | [PDF](es/Hector_Fretes_CV_ES_ATS.pdf) · [Word](es/Hector_Fretes_CV_ES_ATS.docx) | [PDF](en/Hector_Fretes_CV_EN_ATS.pdf) · [Word](en/Hector_Fretes_CV_EN_ATS.docx) |

LinkedIn: [linkedin.com/in/hfretes88](https://www.linkedin.com/in/hfretes88)

## Cómo se generan

Todo el contenido está en [`generador/datos.py`](generador/datos.py). Después de editarlo:

```sh
cd generador
python3 -m venv venv && venv/bin/pip install -r requirements.txt   # sólo la primera vez
./generar.sh
```

Los PDF se imprimen con Chrome headless a partir de HTML (`plantillas.py`) y los Word se arman con python-docx (`gen_docx.py`).

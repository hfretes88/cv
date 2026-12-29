"""Genera el HTML del CV con diseño y el ATS, para imprimir a PDF con Chrome."""
import html
from datos import *

e = html.escape
ACENTO = "#1f6f78"
OSCURO = "#0f4a52"


def etiqueta_pt(t, lang):
    return f' <span class="pt">{T[lang]["parttime"]}</span>' if t.get("parttime") else ""


def diseno(lang):
    tx = T[lang]
    side = []
    side.append(f'<h3>{tx["contacto"]}</h3><p class="c">{e(CONTACTO["ciudad"][lang])}<br>{CONTACTO["tel"]}<br>{CONTACTO["mail"]}<br>{CONTACTO["linkedin"]}</p><p class="dispo"><b>{DISPO[lang]}:</b><br>{" · ".join(f'<span style="white-space:nowrap">{e(x)}</span>' for x in CONTACTO["dispo"][lang].split(" · "))}</p>')
    side.append(f'<h3>{tx["habilidades"]}</h3>')
    for cat, items in HABILIDADES[lang]:
        side.append(f'<h4>{e(cat)}</h4><div class="chips">' + "".join(f"<span>{e(i)}</span>" for i in items) + "</div>")
    side.append(f'<h3>{tx["educacion"]}</h3>')
    for t1, t2 in EDUCACION[lang]:
        side.append(f'<p class="ed"><b>{e(t1)}</b><br><span class="g">{e(t2)}</span></p>')
    side.append(f'<h3>{tx["cursos"]}</h3>')
    for c, a in CURSOS[lang]:
        side.append(f'<p class="cu">{e(c)} <span class="g">· {a}</span></p>')
    side.append(f'<h3>{tx["idiomas"]}</h3>')
    for i, n in IDIOMAS[lang]:
        side.append(f'<p class="cu"><b>{e(i)}:</b> {e(n)}</p>')

    main = [f'<h1>{NOMBRE}</h1><div class="sub">{e(tx["titulo"])}</div>']
    main.append(f'<h2><span>{tx["perfil"]}</span></h2><p class="perfil">{e(tx["texto_perfil"])}</p>')
    main.append(f'<h2><span>{tx["experiencia"]}</span></h2>')
    for t in TRABAJOS:
        main.append(
            '<div class="job">'
            f'<div class="jh"><b>{e(t["empresa"][lang])}</b>{etiqueta_pt(t, lang)}<span class="fecha">{periodo(t, lang)}</span></div>'
            f'<div class="rol"><b>{e(t["puesto"])}</b> · {e(t["stack"])}</div><ul>'
            + "".join(f"<li>{e(p)}</li>" for p in t["puntos"][lang])
            + "</ul></div>"
        )
    main.append(f'<div class="bloque"><h2><span>{tx["anterior"]}</span></h2><table class="ant">')
    for puesto, ees, een, anios, st in ANTERIORES:
        emp = ees if lang == "es" else een
        main.append(f'<tr><td><b>{e(emp)}</b> · {e(puesto)}<br><span class="g">{e(st)}</span></td><td class="a">{anios}</td></tr>')
    main.append("</table></div>")
    main.append(f'<h2 class="pj"><span>{tx["proyecto"]}</span></h2>')
    for p in PROYECTOS:
        main.append(
            f'<div class="job">'
            f'<div class="jh"><b>{e(p["nombre"][lang])}</b><span class="fecha">{p["fecha"]}</span></div>'
            f'<div class="rol">{e(p["stack"])}</div><ul>'
            + "".join(f"<li>{e(x)}</li>" for x in p["puntos"][lang])
            + "</ul></div>"
        )

    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{NOMBRE} CV</title><style>
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; }}
html {{ background: linear-gradient(to right, #eef4f4 62mm, #fff 62mm); -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ margin: 0; font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; color: #222; font-size: 9.6pt; line-height: 1.38; }}
.fondo {{ position: fixed; left: 0; top: -12mm; bottom: -12mm; width: 62mm; background: #eef4f4; z-index: -1; }}
table.hoja {{ width: 100%; border-collapse: collapse; }}
.hoja > tbody > tr > td {{ vertical-align: top; padding: 0; }}
.hoja td.lado {{ width: 62mm; }}
.esp {{ height: 11mm; }}
aside {{ padding: 3mm 6mm 0 8mm; }}
main {{ padding: 1mm 13mm 0 9mm; }}
h1 {{ font-size: 25pt; color: {OSCURO}; margin: 0; line-height: 1.1; }}
.sub {{ color: {ACENTO}; font-weight: bold; font-size: 10.5pt; margin: 3px 0 6px; }}
h2 {{ font-size: 9.5pt; letter-spacing: 2px; text-transform: uppercase; color: {OSCURO}; margin: 11px 0 6px; display: flex; align-items: center; gap: 8px; break-after: avoid; }}
h2::after {{ content: ""; flex: 1; border-top: 1.5px solid #b9d3d5; }}
h3 {{ font-size: 9.5pt; letter-spacing: 2px; text-transform: uppercase; color: {OSCURO}; border-bottom: 1.5px solid {ACENTO}; padding-bottom: 3px; margin: 14px 0 6px; }}
aside h3:first-child {{ margin-top: 0; }}
h4 {{ font-size: 7.8pt; text-transform: uppercase; color: {OSCURO}; margin: 7px 0 3px; letter-spacing: .5px; }}
.chips {{ display: flex; flex-wrap: wrap; gap: 3px; }}
.chips span {{ border: 1px solid #a9c4c6; border-radius: 9px; padding: 0 6px; font-size: 7.8pt; background: #fff; }}
p {{ margin: 0 0 4px; }}
.c {{ line-height: 1.7; font-size: 8.8pt; }}
.dispo {{ font-size: 8.8pt; margin-top: 4px; }}
.dispo b {{ color: {OSCURO}; }}
.ed, .cu {{ font-size: 8.6pt; margin-bottom: 5px; }}
.g {{ color: #777; }}
.perfil {{ text-align: left; }}
.job {{ border-left: 3px solid #c3dadc; padding-left: 8px; margin-bottom: 8px; break-inside: avoid; }}
.jh {{ display: flex; align-items: center; gap: 6px; }}
.jh b {{ font-size: 10pt; }}
.fecha {{ margin-left: auto; background: {ACENTO}; color: #fff; font-size: 8pt; padding: 0 6px; border-radius: 2px; white-space: nowrap; }}
.pt {{ font-size: 7.4pt; color: {ACENTO}; border: 1px solid {ACENTO}; border-radius: 8px; padding: 0 5px; white-space: nowrap; }}
.rol {{ color: #777; font-size: 8.8pt; }}
.rol b {{ color: {ACENTO}; }}
ul {{ margin: 2px 0 0; padding-left: 14px; }}
li {{ margin-bottom: 1px; }}
.bloque {{ break-inside: avoid; }}
table.ant {{ width: 100%; border-collapse: collapse; font-size: 8.8pt; }}
.ant td {{ padding: 2px 0 3px; vertical-align: top; border-bottom: 1px solid #e3eded; }}
.ant td.a {{ text-align: right; white-space: nowrap; color: #555; padding-left: 8px; }}
.ant tr {{ break-inside: avoid; }}
</style></head><body><table class="hoja"><thead><tr><td class="esp" colspan="2"></td></tr></thead><tfoot><tr><td class="esp" colspan="2"></td></tr></tfoot><tbody><tr><td class="lado"><aside>{''.join(side)}</aside></td><td><main>{''.join(main)}</main></td></tr></tbody></table></body></html>"""


def ats(lang):
    tx = T[lang]
    o = [f'<h1>{NOMBRE}</h1><p class="sub">{e(tx["titulo"].replace(" · ", " | "))}</p>',
         f'<p>{e(CONTACTO["ciudad"][lang])} | {CONTACTO["tel"]} | {CONTACTO["mail"]} | https://www.{CONTACTO["linkedin"]}</p>',
         f'<p><b>{DISPO[lang]}:</b> {e(CONTACTO["dispo"][lang].replace(" · ", " | "))}</p>',
         f'<h2>{tx["perfil"].upper()}</h2><p>{e(tx["texto_perfil"])}</p>',
         f'<h2>{tx["experiencia"].upper()}</h2>']
    for t in TRABAJOS:
        pt = f' ({tx["parttime"]})' if t.get("parttime") else ""
        o.append(
            f'<div class="job"><p class="r"><b>{e(t["puesto"])}{pt}</b></p>'
            f'<p class="r">{e(t["empresa"][lang])} — Argentina' .replace("amiPass, Chile (Freelance) — Argentina", "amiPass (Freelance) — Chile")
            + f'</p><p class="r f">{periodo(t, lang)}</p><ul>'
            + "".join(f"<li>{e(p)}</li>" for p in t["puntos"][lang])
            + f'</ul><p><b>{tx["tecnologias"]}:</b> {e(t["stack"].replace(" · ", ", "))}</p></div>'
        )
    o.append(f'<div class="bloque"><h2>{tx["anterior"].upper()}</h2><ul>')
    for puesto, ees, een, anios, st in ANTERIORES:
        o.append(f'<li><b>{e(puesto)}</b> — {e(ees if lang == "es" else een)} — {anios}. {e(st)}</li>')
    o.append("</ul></div>")
    o.append(f'<h2>{tx["proyecto"].upper()}</h2>')
    for p in PROYECTOS:
        o.append(f'<div class="job"><p class="r"><b>{e(p["nombre"][lang])}</b> — {p["fecha"]}</p><ul>'
                 + "".join(f"<li>{e(x)}</li>" for x in p["puntos"][lang])
                 + f'</ul><p><b>{tx["tecnologias"]}:</b> {e(p["stack"].replace(" · ", ", "))}</p></div>')
    o.append(f'<div class="bloque"><h2>{tx["habilidades"].upper()}</h2>'
             + "".join(f"<p class='r'><b>{e(c)}:</b> {e(', '.join(i))}</p>" for c, i in HABILIDADES[lang]) + "</div>")
    o.append(f'<div class="bloque"><h2>{tx["educacion"].upper()}</h2>'
             + "".join(f"<p class='r'><b>{e(a)}</b> — {e(b.replace(' · ', ' — '))}</p>" for a, b in EDUCACION[lang]) + "</div>")
    o.append(f'<div class="bloque"><h2>{tx["cursos"].upper()}</h2>'
             + "".join(f"<p class='r'>{e(c)} — Udemy — {a}</p>" for c, a in CURSOS[lang]) + "</div>")
    o.append(f'<div class="bloque"><h2>{tx["idiomas"].upper()}</h2>'
             + "<p class='r'>" + " · ".join(f"<b>{e(i)}:</b> {e(n)}" for i, n in IDIOMAS[lang]) + "</p>" + "</div>")
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{NOMBRE} CV</title><style>
@page {{ size: A4; margin: 12mm 15mm 11mm; }}
body {{ font-family: Arial, Helvetica, sans-serif; font-size: 9.5pt; line-height: 1.28; color: #000; margin: 0; }}
h1 {{ font-size: 17pt; margin: 0 0 2px; }}
.sub {{ margin: 0 0 2px; }}
h2 {{ font-size: 10.5pt; border-bottom: 1px solid #000; padding-bottom: 2px; margin: 10px 0 4px; break-after: avoid; }}
p {{ margin: 0 0 3px; }}
p.r {{ margin: 0; }}
.f {{ font-style: italic; }}
ul {{ margin: 2px 0 3px; padding-left: 16px; }}
.job {{ margin-bottom: 7px; break-inside: avoid; }}
.bloque {{ break-inside: avoid; }}
</style></head><body>{''.join(o)}</body></html>"""

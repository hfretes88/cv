"""Genera los .docx (diseño y ATS) del CV v2."""
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor

from datos import *

OSCURO = RGBColor(0x0F, 0x4A, 0x52)
ACENTO = RGBColor(0x1F, 0x6F, 0x78)
GRIS = RGBColor(0x77, 0x77, 0x77)


def run(p, texto, bold=False, size=None, color=None, italic=False, font=None):
    r = p.add_run(texto)
    r.bold = bold
    r.italic = italic
    if size:
        r.font.size = Pt(size)
    if color is not None:
        r.font.color.rgb = color
    if font:
        r.font.name = font
    return r


def fmt(p, antes=0, despues=2, keep=False, sangria=None):
    pf = p.paragraph_format
    pf.space_before = Pt(antes)
    pf.space_after = Pt(despues)
    pf.keep_with_next = keep
    pf.keep_together = True
    if sangria is not None:
        pf.left_indent = sangria
    return p


DESPUES_PBDR = ("shd", "tabs", "suppressAutoHyphens", "kinsoku", "wordWrap", "overflowPunct",
                "topLinePunct", "autoSpaceDE", "autoSpaceDN", "bidi", "adjustRightInd", "snapToGrid",
                "spacing", "ind", "contextualSpacing", "mirrorIndents", "suppressOverlap", "jc",
                "textDirection", "textAlignment", "textboxTightWrap", "outlineLvl", "divId", "cnfStyle",
                "rPr", "sectPr", "pPrChange")


def borde_abajo(p, sz, color, space):
    ppr = p._p.get_or_add_pPr()
    bdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="{sz}" w:space="{space}" w:color="{color}"/></w:pBdr>')
    for ch in ppr:
        if ch.tag.split("}")[1] in DESPUES_PBDR:
            ch.addprevious(bdr)
            return
    ppr.append(bdr)


def sombrear(r, hexcolor):
    rpr = r._r.get_or_add_rPr()
    rpr.append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{hexcolor}"/>'))


def vineta(cont, texto, size, keep, sangria=Cm(0.45)):
    p = cont.add_paragraph()
    fmt(p, 0, 1, keep)
    p.paragraph_format.left_indent = sangria
    p.paragraph_format.first_line_indent = -Cm(0.3)
    run(p, "•\u00a0 " + texto, size=size)
    return p


def base(doc, fuente, tam):
    st = doc.styles["Normal"]
    st.font.name = fuente
    st.font.size = Pt(tam)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), fuente)
    st.paragraph_format.space_after = Pt(0)
    st.paragraph_format.line_spacing = 1.1


def margenes(doc, arriba, abajo, izq, der):
    s = doc.sections[0]
    s.page_height, s.page_width = Cm(29.7), Cm(21)
    s.top_margin, s.bottom_margin = Cm(arriba), Cm(abajo)
    s.left_margin, s.right_margin = Cm(izq), Cm(der)
    s.header_distance = Cm(0)
    return s


# ------------------------------------------------------------------ diseño
def diseno(lang, destino):
    tx = T[lang]
    doc = Document()
    base(doc, "Arial", 9.5)
    sec = margenes(doc, 0, 1.0, 0, 1.2)

    W_LADO, W_CUERPO = 3515, 7710  # twips: 6,2 cm y 13,6 cm
    tabla = doc.add_table(rows=2, cols=2)
    tbl = tabla._tbl
    # tblPr en el orden que exige el esquema
    for ch in list(tbl.tblPr):
        tbl.tblPr.remove(ch)
    for xml in (
        f'<w:tblW {nsdecls("w")} w:w="{W_LADO + W_CUERPO}" w:type="dxa"/>',
        f'<w:jc {nsdecls("w")} w:val="left"/>',
        f'<w:tblInd {nsdecls("w")} w:w="0" w:type="dxa"/>',
        f'<w:tblBorders {nsdecls("w")}><w:top w:val="nil"/><w:left w:val="nil"/><w:bottom w:val="nil"/><w:right w:val="nil"/><w:insideH w:val="nil"/><w:insideV w:val="nil"/></w:tblBorders>',
        f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>',
        f'<w:tblCellMar {nsdecls("w")}><w:top w:w="0" w:type="dxa"/><w:left w:w="0" w:type="dxa"/><w:bottom w:w="0" w:type="dxa"/><w:right w:w="0" w:type="dxa"/></w:tblCellMar>',
        f'<w:tblLook {nsdecls("w")} w:val="0000" w:firstRow="0" w:lastRow="0" w:firstColumn="0" w:lastColumn="0" w:noHBand="1" w:noVBand="1"/>',
    ):
        tbl.tblPr.append(parse_xml(xml))
    grid = tbl.tblGrid
    for col, w in zip(grid.findall(qn("w:gridCol")), (W_LADO, W_CUERPO)):
        col.set(qn("w:w"), str(w))

    def celda(c, w, sombra, mar):
        tcpr = c._tc.get_or_add_tcPr()
        for ch in list(tcpr):
            tcpr.remove(ch)
        tcpr.append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="{w}" w:type="dxa"/>'))
        if sombra:
            tcpr.append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="EEF4F4"/>'))
        izq, der = mar
        tcpr.append(parse_xml(f'<w:tcMar {nsdecls("w")}><w:left w:w="{izq}" w:type="dxa"/><w:right w:w="{der}" w:type="dxa"/></w:tcMar>'))

    # fila 0: espacio superior que se repite en cada hoja (encabezado de tabla)
    fila0, fila1 = tabla.rows
    trpr = fila0._tr.get_or_add_trPr()
    trpr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
    trpr.append(parse_xml(f'<w:trHeight {nsdecls("w")} w:val="624" w:hRule="exact"/>'))
    trpr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
    for c, w, s in zip(fila0.cells, (W_LADO, W_CUERPO), (True, False)):
        celda(c, w, s, (0, 0))
        c.paragraphs[0].paragraph_format.space_after = Pt(0)
        c.paragraphs[0].runs or c.paragraphs[0].add_run().font.size  # vacía
        c.paragraphs[0].paragraph_format.line_spacing = Pt(1)
    lado, cuerpo = fila1.cells
    celda(lado, W_LADO, True, (454, 300))
    celda(cuerpo, W_CUERPO, False, (400, 0))
    TAB = Cm(13.6 - 0.71 - 0.02)

    def titulo_lado(t, primero=False):
        p = lado.add_paragraph() if not primero else lado.paragraphs[0]
        fmt(p, 0 if primero else 10, 4, True)
        run(p, t.upper(), bold=True, size=9.5, color=OSCURO)
        borde_abajo(p, 10, "1F6F78", 2)

    titulo_lado(tx["contacto"], True)
    for linea in (CONTACTO["ciudad"][lang], CONTACTO["tel"], CONTACTO["mail"], CONTACTO["linkedin"]):
        run(fmt(lado.add_paragraph(), 0, 2), linea, size=8.8)
    q = fmt(lado.add_paragraph(), 3, 2)
    run(q, f"{DISPO[lang]}: ", bold=True, size=8.8, color=OSCURO)
    run(q, CONTACTO["dispo"][lang].replace("GMT-3", "GMT\u20113"), size=8.8)
    titulo_lado(tx["habilidades"])
    for cat, items in HABILIDADES[lang]:
        run(fmt(lado.add_paragraph(), 4, 1, True), cat.upper(), bold=True, size=7.8, color=OSCURO)
        run(fmt(lado.add_paragraph(), 0, 1), " · ".join(items), size=8.4)
    titulo_lado(tx["educacion"])
    for a, b in EDUCACION[lang]:
        run(fmt(lado.add_paragraph(), 0, 0, True), a, bold=True, size=8.6)
        run(fmt(lado.add_paragraph(), 0, 4), b, size=8.4, color=GRIS)
    titulo_lado(tx["cursos"])
    for c, a in CURSOS[lang]:
        p = fmt(lado.add_paragraph(), 0, 3)
        run(p, c, size=8.6)
        run(p, f" · {a}", size=8.6, color=GRIS)
    titulo_lado(tx["idiomas"])
    for i, n in IDIOMAS[lang]:
        p = fmt(lado.add_paragraph(), 0, 2)
        run(p, f"{i}: ", bold=True, size=8.6)
        run(p, n, size=8.6)

    # ---- cuerpo: una fila por bloque, cada una sin cortarse entre hojas
    estado = {"c": cuerpo, "vacio": True}

    def vmerge(c, valor):
        tcpr = c._tc.get_or_add_tcPr()
        el = parse_xml(f'<w:vMerge {nsdecls("w")} w:val="{valor}"/>' if valor else f'<w:vMerge {nsdecls("w")}/>')
        tcpr.find(qn("w:tcW")).addnext(el)

    vmerge(lado, "restart")
    fila1._tr.get_or_add_trPr().append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

    def nueva_fila():
        fila = tabla.add_row()
        fila._tr.get_or_add_trPr().append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        l, c = fila.cells
        celda(l, W_LADO, True, (454, 300))
        vmerge(l, None)
        celda(c, W_CUERPO, False, (400, 0))
        estado["c"], estado["vacio"] = c, True

    def par():
        if estado["vacio"]:
            estado["vacio"] = False
            return estado["c"].paragraphs[0]
        return estado["c"].add_paragraph()

    p = fmt(par(), 0, 2)
    run(p, NOMBRE, bold=True, size=24, color=OSCURO)
    run(fmt(par(), 0, 4), tx["titulo"], bold=True, size=10.5, color=ACENTO)

    def titulo(t):
        q = fmt(par(), 9, 4)
        run(q, t.upper(), bold=True, size=9.5, color=OSCURO)
        borde_abajo(q, 6, "B9D3D5", 2)

    def cabecera(izq, fecha, pt=False):
        q = fmt(par(), 5, 0)
        q.paragraph_format.tab_stops.add_tab_stop(TAB, WD_TAB_ALIGNMENT.RIGHT)
        run(q, izq, bold=True, size=10)
        if pt:
            run(q, f"  ({tx['parttime']})", size=8.4, color=ACENTO, bold=True)
        q.add_run("\t")
        r = run(q, f" {fecha} ", size=8.2, color=RGBColor(0xFF, 0xFF, 0xFF))
        sombrear(r, "1F6F78")

    def vin(x):
        q = fmt(par(), 0, 1)
        q.paragraph_format.left_indent = Cm(0.45)
        q.paragraph_format.first_line_indent = -Cm(0.3)
        run(q, "•\u00a0 " + x, size=9.2)

    titulo(tx["perfil"])
    run(fmt(par(), 0, 2), tx["texto_perfil"], size=9.5)
    titulo(tx["experiencia"])
    for k, t in enumerate(TRABAJOS):
        if k:
            nueva_fila()
        cabecera(t["empresa"][lang], periodo(t, lang), t.get("parttime"))
        q = fmt(par(), 0, 1)
        run(q, t["puesto"], bold=True, size=8.8, color=ACENTO)
        run(q, " · " + t["stack"], size=8.8, color=GRIS)
        for x in t["puntos"][lang]:
            vin(x)
    nueva_fila()
    titulo(tx["anterior"])
    for puesto, ees, een, anios, st in ANTERIORES:
        q = fmt(par(), 2, 0)
        q.paragraph_format.tab_stops.add_tab_stop(TAB, WD_TAB_ALIGNMENT.RIGHT)
        run(q, ees if lang == "es" else een, bold=True, size=8.8)
        run(q, f" · {puesto}\t{anios}", size=8.8)
        run(fmt(par(), 0, 1), st, size=8.4, color=GRIS)
    for k, pr in enumerate(PROYECTOS):
        nueva_fila()
        if k == 0:
            titulo(tx["proyecto"])
        cabecera(pr["nombre"][lang], pr["fecha"])
        run(fmt(par(), 0, 1), pr["stack"], size=8.8, color=GRIS)
        for x in pr["puntos"][lang]:
            vin(x)

    # sin "mantener con el siguiente" dentro de la tabla: el corte lo manejan las filas
    for fila in tabla.rows:
        for c in fila.cells:
            for q in c.paragraphs:
                q.paragraph_format.keep_with_next = False

    doc.save(destino)


# ------------------------------------------------------------------ ATS
def ats(lang, destino):
    tx = T[lang]
    doc = Document()
    base(doc, "Arial", 9.5)
    margenes(doc, 1.2, 1.1, 1.5, 1.5)

    def titulo(t):
        q = fmt(doc.add_paragraph(), 9, 3, True)
        run(q, t.upper(), bold=True, size=10.5)
        borde_abajo(q, 6, "000000", 1)

    run(fmt(doc.add_paragraph(), 0, 1), NOMBRE, bold=True, size=17)
    run(fmt(doc.add_paragraph(), 0, 0), tx["titulo"].replace(" · ", " | "))
    run(fmt(doc.add_paragraph(), 0, 0),
        f'{CONTACTO["ciudad"][lang]} | {CONTACTO["tel"]} | {CONTACTO["mail"]} | https://www.{CONTACTO["linkedin"]}')
    q = fmt(doc.add_paragraph(), 0, 0)
    run(q, f"{DISPO[lang]}: ", bold=True)
    run(q, CONTACTO["dispo"][lang].replace(" · ", " | "))
    titulo(tx["perfil"])
    run(fmt(doc.add_paragraph(), 0, 0), tx["texto_perfil"])
    titulo(tx["experiencia"])
    for t in TRABAJOS:
        pt = f' ({tx["parttime"]})' if t.get("parttime") else ""
        run(fmt(doc.add_paragraph(), 6, 0, True), t["puesto"] + pt, bold=True)
        emp = t["empresa"][lang]
        lugar = "Chile" if "amiPass" in emp else "Argentina"
        emp = emp.replace(", Chile", "")
        run(fmt(doc.add_paragraph(), 0, 0, True), f"{emp} — {lugar}")
        run(fmt(doc.add_paragraph(), 0, 1, True), periodo(t, lang), italic=True)
        for x in t["puntos"][lang]:
            vineta(doc, x, 9.5, True)
        q = fmt(doc.add_paragraph(), 1, 0)
        run(q, f'{tx["tecnologias"]}: ', bold=True)
        run(q, t["stack"].replace(" · ", ", "))
    titulo(tx["anterior"])
    for k, (puesto, ees, een, anios, st) in enumerate(ANTERIORES):
        q = vineta(doc, "", 9.5, k < len(ANTERIORES) - 1)
        q.runs[0].text = "•\u00a0 "
        run(q, puesto, bold=True)
        run(q, f" — {ees if lang == 'es' else een} — {anios}. {st}")
    titulo(tx["proyecto"])
    for pr in PROYECTOS:
        q = fmt(doc.add_paragraph(), 4, 1, True)
        run(q, pr["nombre"][lang], bold=True)
        run(q, f' — {pr["fecha"]}')
        for x in pr["puntos"][lang]:
            vineta(doc, x, 9.5, True)
        q = fmt(doc.add_paragraph(), 1, 0)
        run(q, f'{tx["tecnologias"]}: ', bold=True)
        run(q, pr["stack"].replace(" · ", ", "))
    titulo(tx["habilidades"])
    for k, (c, i) in enumerate(HABILIDADES[lang]):
        q = fmt(doc.add_paragraph(), 0, 0, k < len(HABILIDADES[lang]) - 1)
        run(q, f"{c}: ", bold=True)
        run(q, ", ".join(i))
    titulo(tx["educacion"])
    for a, b in EDUCACION[lang]:
        q = fmt(doc.add_paragraph(), 0, 0, True)
        run(q, a, bold=True)
        run(q, " — " + b.replace(" · ", " — "))
    titulo(tx["cursos"])
    for c, a in CURSOS[lang]:
        run(fmt(doc.add_paragraph(), 0, 0, True), f"{c} — Udemy — {a}")
    titulo(tx["idiomas"])
    q = fmt(doc.add_paragraph(), 0, 0)
    for k, (i, n) in enumerate(IDIOMAS[lang]):
        if k:
            run(q, " · ")
        run(q, f"{i}: ", bold=True)
        run(q, n)
    doc.save(destino)


if __name__ == "__main__":
    for lang in ("es", "en"):
        diseno(lang, f"out/{lang}.docx")
        ats(lang, f"out/{lang}_ATS.docx")
    print("ok")

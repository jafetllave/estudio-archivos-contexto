"""Construye el artículo IEEE (A4, dos columnas) a partir de la plantilla oficial.

- Las citas se escriben en el texto como [@clave] o [@clave1,clave2] y se numeran
  automáticamente en orden de primera aparición (regla IEEE).
- El contenido está en contenido.py; las cifras salen de datos/resultados.json.
"""
import copy
import json
import os
import re
import sys

import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.join(AQUI, "..")
sys.path.insert(0, AQUI)
import contenido  # noqa: E402

R = json.load(open(os.path.join(RAIZ, "datos", "resultados.json"), encoding="utf-8"))
K = json.load(open(os.path.join(RAIZ, "datos", "kappa.json"), encoding="utf-8"))
bloques, referencias = contenido.construir(R, K)

# ---------- numeración IEEE por orden de aparición ----------
orden = []
CITA = re.compile(r"\[@([a-z0-9_,\s]+)\]")


def numerar(texto: str) -> str:
    def rep(m):
        claves = [c.strip() for c in m.group(1).split(",")]
        nums = []
        for c in claves:
            if c not in referencias:
                raise KeyError(f"referencia desconocida: {c}")
            if c not in orden:
                orden.append(c)
            nums.append(orden.index(c) + 1)
        nums.sort()
        # rangos consecutivos de 3 o más: [3]–[5]
        partes, i = [], 0
        while i < len(nums):
            j = i
            while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
                j += 1
            if j - i >= 2:
                partes.append(f"[{nums[i]}]–[{nums[j]}]")
            else:
                partes.extend(f"[{n}]" for n in nums[i:j + 1])
            i = j + 1
        return ", ".join(partes)
    return CITA.sub(rep, texto)


# ---------- documento ----------
doc = docx.Document(os.path.join(RAIZ, "plantilla_transicional.docx"))
body = doc.element.body
secciones = doc.sections
sect_titulo = copy.deepcopy(secciones[0]._sectPr)
sect_cuerpo = copy.deepcopy(secciones[3]._sectPr)
for el in list(body):
    body.remove(el)
# sectPr final del cuerpo = dos columnas, continua
tipo = sect_cuerpo.find(qn("w:type"))
body.append(sect_cuerpo)


def parrafo(estilo, texto="", alinear=None):
    p = doc.add_paragraph(style=estilo)
    if texto:
        agregar_runs(p, texto)
    if alinear is not None:
        p.alignment = alinear
    return p


MARCAS = re.compile(r"(\*\*.+?\*\*|_.+?_|`.+?`)")


def agregar_runs(p, texto):
    """Soporta **negrita**, _cursiva_ y `código` dentro del texto."""
    texto = numerar(texto)
    for trozo in MARCAS.split(texto):
        if not trozo:
            continue
        if trozo.startswith("**"):
            r = p.add_run(trozo[2:-2])
            r.bold = True
        elif trozo.startswith("_") and trozo.endswith("_") and len(trozo) > 2:
            r = p.add_run(trozo[1:-1])
            r.italic = True
        elif trozo.startswith("`"):
            r = p.add_run(trozo[1:-1])
            r.font.name = "Courier New"
            r.font.size = Pt(9)
        else:
            p.add_run(trozo)


def bordes_tabla(tabla):
    tbl = tabla._tbl
    tblPr = tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for lado in ("top", "bottom", "insideH"):
        e = OxmlElement(f"w:{lado}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), "6" if lado != "insideH" else "2")
        e.set(qn("w:color"), "000000")
        b.append(e)
    tblPr.append(b)


# título y autor (sección de una columna)
parrafo("paper title", contenido.TITULO)
pa = parrafo("Author")
for i, linea in enumerate(contenido.AUTOR):
    run = pa.add_run(linea)
    if i == 0:
        run.bold = False
    if i < len(contenido.AUTOR) - 1:
        run.add_break()
pa.alignment = WD_ALIGN_PARAGRAPH.CENTER
pPr = pa._p.get_or_add_pPr()
pPr.append(sect_titulo)

# cuerpo
for b in bloques:
    t = b[0]
    if t == "resumen":
        p = parrafo("Abstract")
        r = p.add_run("Resumen—")
        r.bold = True
        r.italic = True
        agregar_runs(p, b[1])
        for run in p.runs:
            run.bold = True
    elif t == "claves":
        p = parrafo("Keywords")
        r = p.add_run("Palabras clave—")
        r.italic = True
        r.bold = True
        r2 = p.add_run(b[1])
        r2.italic = True
        r2.bold = True
    elif t == "h1":
        parrafo("Heading 1", b[1])
    elif t == "h2":
        parrafo("Heading 2", b[1])
    elif t == "p":
        parrafo("Body Text", b[1])
    elif t == "lista":
        for item in b[1]:
            parrafo("bullet list", item)
    elif t == "figura":
        _, ruta, ancho, pie = b
        p = doc.add_paragraph(style="Normal")
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(os.path.join(RAIZ, ruta), width=Inches(ancho))
        parrafo("figure caption", pie)
    elif t == "tabla":
        _, titulo, filas, anchos = b
        parrafo("table head", titulo)
        tabla = doc.add_table(rows=len(filas), cols=len(filas[0]))
        tabla.alignment = WD_TABLE_ALIGNMENT.CENTER
        bordes_tabla(tabla)
        for i, fila in enumerate(filas):
            for j, val in enumerate(fila):
                c = tabla.cell(i, j)
                c.width = Inches(anchos[j])
                pp = c.paragraphs[0]
                pp.style = doc.styles["Normal"]
                pp.alignment = WD_ALIGN_PARAGRAPH.LEFT if j == 0 else WD_ALIGN_PARAGRAPH.CENTER
                run = pp.add_run(numerar(str(val)))
                run.font.size = Pt(8)
                run.bold = i == 0
        doc.add_paragraph(style="Normal")
    else:
        raise ValueError(t)

# referencias en orden de aparición
parrafo("Heading 5", "Referencias")
no_citadas = [k for k in referencias if k not in orden]
if no_citadas:
    raise SystemExit(f"Referencias sin citar (referencias ciegas): {no_citadas}")
for clave in orden:
    parrafo("references", referencias[clave])

salida = os.path.join(AQUI, "ARTICULO_FINAL_LLAVE_AGUILAR.docx")
doc.save(salida)


def ajustar_plantilla(ruta):
    """Etiqueta TABLA en español y pie de página sin el texto de ejemplo de IEEE."""
    import shutil
    import tempfile
    import zipfile
    tmp = tempfile.mktemp(suffix=".docx")
    with zipfile.ZipFile(ruta) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            datos = zin.read(item.filename)
            if item.filename == "word/numbering.xml":
                datos = datos.replace(b'w:val="TABLE %1. "', b'w:val="TABLA %1. "')
            if item.filename.startswith("word/footer"):
                datos = re.sub(rb"(<w:t[^>]*>)[^<]*(</w:t>)", rb"\1\2", datos)
            zout.writestr(item, datos)
    shutil.move(tmp, ruta)


ajustar_plantilla(salida)
print("guardado", salida, "| referencias:", len(orden))
print("orden:", orden)

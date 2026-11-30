"""Auditoría manual de desacuerdos (crítico -> revisión del autor).

Sin argumentos: genera REVISION_KAPPA_desacuerdos.xlsx con las secciones en las
que el clasificador de títulos (A) y el de cuerpo (B) no coinciden.
Con --resumir: lee la columna "Autor" (A, B u otra categoría) y guarda el
resultado de la auditoría en datos/kappa.json.
"""
import csv
import json
import os
import sys

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

RAIZ = os.path.join(os.path.dirname(__file__), "..")
DAT = os.path.join(RAIZ, "datos")
HOJA = os.path.join(RAIZ, "REVISION_KAPPA_desacuerdos.xlsx")
CATS = ["A", "B", "Descripción del proyecto", "Compilación y ejecución", "Pruebas", "Estilo y convenciones",
        "Arquitectura y estructura", "Flujo Git y PR", "Restricciones y seguridad",
        "Herramientas y dependencias", "Documentación", "Otro"]


def crear():
    filas = [r for r in csv.DictReader(open(os.path.join(DAT, "muestra_kappa.csv"), encoding="utf-8"))
             if r["acuerdo"] == "False"]
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Desacuerdos"
    ws.append(["n", "repositorio", "archivo", "título de la sección", "inicio del texto",
               "Opción A (clasificador títulos)", "Opción B (clasificador cuerpo)", "Autor"])
    for r in filas:
        repo, formato, _ = r["id"].split("|")
        ws.append([int(r["n"]), repo, formato, r["titulo"], r["inicio"],
                   r["clasificador_titulos"], r["clasificador_cuerpo"], ""])
    ws2 = wb.create_sheet("Opciones")
    for c in CATS:
        ws2.append([c])
    dv = DataValidation(type="list", formula1=f"=Opciones!$A$1:$A${len(CATS)}", allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"H2:H{len(filas) + 1}")
    for c in ws[1]:
        c.font = Font(bold=True)
    ws["H1"].fill = PatternFill("solid", fgColor="FFF2CC")
    for col, w in zip("ABCDEFGH", [5, 26, 20, 30, 70, 26, 26, 22]):
        ws.column_dimensions[col].width = w
    for fila in ws.iter_rows(min_row=2):
        for c in fila:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "A2"
    wb.save(HOJA)
    print("hoja creada con", len(filas), "desacuerdos:", os.path.abspath(HOJA))


def resumir():
    ws = openpyxl.load_workbook(HOJA).active
    a = b = otra = vacias = 0
    for fila in ws.iter_rows(min_row=2, values_only=True):
        ea, eb, autor = fila[5], fila[6], fila[7]
        valor = str(autor).strip() if autor else ""
        if not valor:
            vacias += 1
        elif valor.upper() == "A" or valor == ea:
            a += 1
        elif valor.upper() == "B" or valor == eb:
            b += 1
        else:
            otra += 1
    res = {"revisadas": a + b + otra, "a_favor_titulos": a, "a_favor_cuerpo": b,
           "otra_categoria": otra, "sin_revisar": vacias}
    k = json.load(open(os.path.join(DAT, "kappa.json"), encoding="utf-8"))
    k["auditoria_autor"] = res
    json.dump(k, open(os.path.join(DAT, "kappa.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(res)


if __name__ == "__main__":
    resumir() if "--resumir" in sys.argv else crear()

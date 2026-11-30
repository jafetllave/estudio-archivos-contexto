"""Etapa 4b (Crítico): acuerdo entre el clasificador de títulos (A) y el de cuerpo (B).

Toma una muestra aleatoria de 100 secciones (semilla 42), calcula el kappa de
Cohen entre ambos clasificadores y guarda la muestra y los desacuerdos para la
auditoría manual del autor.
"""
import csv
import json
import os
import random
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(__file__))
from contextmining import clasificador as cl, clasificador_cuerpo as cc, critico as cr  # noqa: E402

RAIZ = os.path.join(os.path.dirname(__file__), "..")
DAT = os.path.join(RAIZ, "datos")
SEMILLA, TAM = 42, 100

# cuerpos completos de cada sección (mismo id que secciones.csv)
archivos = json.load(open(os.path.join(DAT, "archivos.json"), encoding="utf-8"))
cuerpos = {}
for a in archivos:
    if a["symlink"]:
        continue
    for i, s in enumerate(cl.dividir_secciones(a["contenido"])):
        cuerpos[f'{a["repo"]}|{a["formato"]}|{i}'] = s["cuerpo"]

filas = list(csv.DictReader(open(os.path.join(DAT, "secciones.csv"), encoding="utf-8")))
random.seed(SEMILLA)
muestra = random.sample(filas, TAM)

a_lab = [f["categoria"] for f in muestra]
b_lab = [cc.clasificar_cuerpo(cuerpos[f["id"]]) for f in muestra]
k = cr.kappa_cohen(a_lab, b_lab)
po = sum(x == y for x, y in zip(a_lab, b_lab)) / TAM

# acuerdo según la confianza del clasificador de títulos
por_conf = {}
for f, x, y in zip(muestra, a_lab, b_lab):
    por_conf.setdefault(f["confianza"], []).append(x == y)
apc = {c: (len(v), round(sum(v) / len(v), 2)) for c, v in por_conf.items()}

# kappa sobre todas las secciones (no solo la muestra)
todas_a = [f["categoria"] for f in filas]
todas_b = [cc.clasificar_cuerpo(cuerpos[f["id"]]) for f in filas]
k_total = cr.kappa_cohen(todas_a, todas_b)

with open(os.path.join(DAT, "muestra_kappa.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["n", "id", "titulo", "inicio", "clasificador_titulos", "clasificador_cuerpo", "acuerdo"])
    for n, (f, x, y) in enumerate(zip(muestra, a_lab, b_lab), 1):
        w.writerow([n, f["id"], f["titulo"], f["inicio"], x, y, x == y])

res = {"semilla": SEMILLA, "tamano_muestra": TAM, "kappa": round(k, 3), "acuerdo_observado": round(po, 2),
       "desacuerdos": TAM - round(po * TAM), "acuerdo_por_confianza": apc,
       "kappa_todas_las_secciones": round(k_total, 3), "secciones_totales": len(filas),
       "pares_desacuerdo_frecuentes": [[f"{x} / {y}", n] for (x, y), n in
                                       Counter((x, y) for x, y in zip(a_lab, b_lab) if x != y).most_common(5)]}
ruta_kappa = os.path.join(DAT, "kappa.json")
if os.path.exists(ruta_kappa):  # conservar la auditoría manual si ya se hizo
    previo = json.load(open(ruta_kappa, encoding="utf-8"))
    if "auditoria_autor" in previo:
        res["auditoria_autor"] = previo["auditoria_autor"]
json.dump(res, open(ruta_kappa, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))

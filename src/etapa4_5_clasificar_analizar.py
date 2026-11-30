"""Etapas 4 (Clasificador/Crítico) y 5 (Analizador): métricas, tablas y figuras."""
import csv
import json
import os
import statistics as st
import sys
from collections import Counter
from datetime import datetime, timezone

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(__file__))
from contextmining import clasificador as cl, critico as cr  # noqa: E402

RAIZ = os.path.join(os.path.dirname(__file__), "..")
DAT = os.path.join(RAIZ, "datos")
FIG = os.path.join(RAIZ, "figuras")
CORTE = datetime(2026, 11, 25, tzinfo=timezone.utc)
plt.rcParams.update({"font.family": "Times New Roman", "font.size": 9})


def cargar(n):
    return json.load(open(os.path.join(DAT, n), encoding="utf-8"))


repos = cargar("repos.json")
archivos = cargar("archivos.json")
hist = cargar("historial.json")["historial"] if os.path.exists(os.path.join(DAT, "historial.json")) else {}
R = {}

# ---------- RQ1: adopción ----------
N = len(repos)
con = {a["repo"] for a in archivos}
R["N"] = N
R["repos_con_archivo"] = len(con)
R["pct_adopcion"] = round(100 * len(con) / N, 1)
R["archivos"] = len(archivos)
R["por_formato"] = Counter(a["formato"] for a in archivos).most_common()
formatos_repo = Counter(len({a["formato"] for a in archivos if a["repo"] == r}) for r in con)
R["formatos_por_repo"] = sorted(formatos_repo.items())
R["symlinks"] = sum(a["symlink"] for a in archivos)
# AGENTS.md + CLAUDE.md juntos
fr = {}
for a in archivos:
    fr.setdefault(a["repo"], set()).add(a["formato"])
R["agents_y_claude"] = sum(1 for s in fr.values() if {"AGENTS.md", "CLAUDE.md"} <= s)
# adopción por lenguaje (top 8 lenguajes)
leng = Counter(r["lenguaje"] for r in repos)
R["adopcion_lenguaje"] = [(l, n, sum(1 for r in repos if r["lenguaje"] == l and r["repo"] in con))
                          for l, n in leng.most_common(8)]
# adopción por tercil de estrellas
ordenados = sorted(repos, key=lambda r: -r["estrellas"])
ter = [ordenados[i * N // 3:(i + 1) * N // 3] for i in range(3)]
R["adopcion_tercil"] = [(t[-1]["estrellas"], t[0]["estrellas"], len(t), sum(r["repo"] in con for r in t)) for t in ter]

# ---------- RQ2: estructura y contenido ----------
reales = [a for a in archivos if not a["symlink"]]
filas_sec, tam, nsec = [], [], []
cat_por_archivo = []
estilos = Counter()
for a in reales:
    secs = cl.dividir_secciones(a["contenido"])
    tam.append(len(a["contenido"].splitlines()))
    nsec.append(len(secs))
    cats = set()
    for i, s in enumerate(secs):
        c, conf = cl.clasificar_seccion(s["titulo"], s["cuerpo"])
        cats.add(c)
        filas_sec.append({"id": f'{a["repo"]}|{a["formato"]}|{i}', "repo": a["repo"], "formato": a["formato"],
                          "titulo": s["titulo"], "nivel": s["nivel"], "categoria": c, "confianza": conf,
                          "inicio": s["cuerpo"][:240].replace("\n", " ")})
    cat_por_archivo.append(cats)
    e = cl.estilos_instruccion(a["contenido"])
    estilos.update(k for k, v in e.items() if v)
R["archivos_reales"] = len(reales)
R["lineas_mediana"] = st.median(tam)
R["lineas_p25_p75"] = (sorted(tam)[len(tam) // 4], sorted(tam)[3 * len(tam) // 4])
R["lineas_max"] = max(tam)
R["secciones_mediana"] = st.median(nsec)
R["sin_encabezados"] = sum(1 for a in reales if not any(cl.ENCABEZADO.match(l) for l in a["contenido"].splitlines()))
R["total_secciones"] = len(filas_sec)
R["confianza"] = Counter(f["confianza"] for f in filas_sec).most_common()
pres = Counter(c for cats in cat_por_archivo for c in cats)
R["presencia_categoria"] = [(c, n, round(100 * n / len(reales), 1)) for c, n in pres.most_common()]
R["pct_prohibitivo"] = round(100 * estilos["prohibitivo"] / len(reales), 1)
R["pct_prescriptivo"] = round(100 * estilos["prescriptivo"] / len(reales), 1)
with open(os.path.join(DAT, "secciones.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(filas_sec[0]))
    w.writeheader()
    w.writerows(filas_sec)

# ---------- RQ3: evolución ----------
commits_arch, edades, tipos, agentes_c, total_c, una_vez = [], [], Counter(), 0, 0, 0
dias_entre = []
meses = Counter()
antes_ventana = 0
por_formato_commits = {}
crecimiento = []  # líneas netas acumuladas / líneas iniciales
filas_hist = []
for a in reales:
    reg = hist.get(a["repo"], {}).get(a["formato"])
    if not reg or not reg["commits"]:
        continue
    h = sorted(reg["commits"], key=lambda c: datetime.fromisoformat(c["fecha"].replace("Z", "+00:00")))
    en_ventana = reg["creado_en_ventana"]
    commits_arch.append(len(h))
    por_formato_commits.setdefault(a["formato"], []).append(len(h))
    if len(h) == 1 and en_ventana:
        una_vez += 1
    fechas = [datetime.fromisoformat(c["fecha"].replace("Z", "+00:00")) for c in h]
    if en_ventana:
        edades.append((CORTE - fechas[0]).days)
        meses[fechas[0].strftime("%Y-%m")] += 1
        ini = h[0]["agregadas"] or 1
        neto = sum(c["agregadas"] - c["eliminadas"] for c in h)
        crecimiento.append(neto / ini)
    else:
        antes_ventana += 1
    dias_entre += [(b - x).total_seconds() / 86400 for x, b in zip(fechas, fechas[1:])]
    for i, c in enumerate(h):
        tipos[cr.tipo_cambio(c["agregadas"], c["eliminadas"], i == 0 and en_ventana)] += 1
        total_c += 1
        agentes_c += cr.es_autor_agente(c["autor"])
    filas_hist.append({"repo": a["repo"], "formato": a["formato"], "commits": len(h),
                       "creado_en_ventana": en_ventana, "primer_commit": h[0]["fecha"],
                       "ultimo_commit": h[-1]["fecha"]})
R["creados_antes_2025"] = antes_ventana
R["creados_en_ventana"] = len(edades)
R["commits_por_formato_mediana"] = {f: st.median(v) for f, v in por_formato_commits.items()}
R["crecimiento_mediano"] = round(st.median(crecimiento), 2) if crecimiento else None
R["pct_con_10_o_mas"] = round(100 * sum(n >= 10 for n in commits_arch) / len(commits_arch), 1) if commits_arch else None
R["dias_hasta_ultimo_cambio_mediana"] = st.median(
    [(CORTE - datetime.fromisoformat(f["ultimo_commit"].replace("Z", "+00:00"))).days for f in filas_hist]) if filas_hist else None
if filas_hist:
    with open(os.path.join(DAT, "historial_resumen.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filas_hist[0]))
        w.writeheader()
        w.writerows(filas_hist)
R["archivos_con_historial"] = len(commits_arch)
R["commits_total"] = total_c
R["commits_mediana"] = st.median(commits_arch) if commits_arch else None
R["commits_max"] = max(commits_arch) if commits_arch else None
R["pct_un_solo_commit"] = round(100 * una_vez / len(edades), 1) if edades else None
R["edad_mediana_dias"] = st.median(edades) if edades else None
R["dias_entre_mediana"] = round(st.median(dias_entre), 1) if dias_entre else None
R["pct_cambios_mismo_dia"] = round(100 * sum(g < 1 for g in dias_entre) / len(dias_entre), 1) if dias_entre else None
R["pct_cambios_semana"] = round(100 * sum(g <= 7 for g in dias_entre) / len(dias_entre), 1) if dias_entre else None
R["repos_fallidos_historial"] = len(json.load(open(os.path.join(DAT, "historial.json"), encoding="utf-8"))["fallidos"])
R["tipos_cambio"] = tipos.most_common()
R["pct_commits_agente"] = round(100 * agentes_c / total_c, 1) if total_c else None
R["creacion_por_mes"] = sorted(meses.items())
json.dump(R, open(os.path.join(DAT, "resultados.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(R, ensure_ascii=False, indent=1))

# ---------- Figuras ----------
gris = "#4a4a4a"
fig, ax = plt.subplots(figsize=(3.4, 2.0))
fmts, cnt = zip(*R["por_formato"])
ax.barh(fmts[::-1], cnt[::-1], color=gris)
for y, v in enumerate(cnt[::-1]):
    ax.text(v + 0.5, y, str(v), va="center", fontsize=8)
ax.set_xlabel("Número de repositorios")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig_formatos.png"), dpi=300)

fig, ax = plt.subplots(figsize=(3.4, 2.4))
cats, _, pct = zip(*R["presencia_categoria"])
ax.barh(cats[::-1], pct[::-1], color=gris)
for y, v in enumerate(pct[::-1]):
    ax.text(v + 1, y, f"{v:.0f}%", va="center", fontsize=8)
ax.set_xlabel("% de archivos con la categoría")
ax.set_xlim(0, 105)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig_categorias.png"), dpi=300)

if meses:
    fig, ax = plt.subplots(figsize=(3.4, 1.9))
    m, v = zip(*R["creacion_por_mes"])
    ax.bar(range(len(m)), v, color=gris)
    paso = max(1, len(m) // 6)
    ax.set_xticks(range(0, len(m), paso))
    ax.set_xticklabels([m[i] for i in range(0, len(m), paso)], rotation=30, ha="right", fontsize=7)
    ax.set_ylabel("Archivos creados")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "fig_creacion.png"), dpi=300)

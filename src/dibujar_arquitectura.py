"""Genera la figura de la arquitectura del pipeline (Fig. 1 del artículo)."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

plt.rcParams.update({"font.family": "Times New Roman", "font.size": 6.5})
fig, ax = plt.subplots(figsize=(3.45, 2.2))
ax.set_xlim(0, 100)
ax.set_ylim(0, 70)
ax.axis("off")


def caja(x, y, w, h, texto, relleno="#ffffff", borde="#222222", estilo="-"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1.5",
                                fc=relleno, ec=borde, lw=0.8, ls=estilo))
    ax.text(x + w / 2, y + h / 2, texto, ha="center", va="center")


def flecha(x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", lw=0.7, color="#222222"))


# fila superior: etapas 1-3 (izquierda a derecha)
caja(2, 50, 27, 14, "1. Recolector\nAPI de búsqueda\nde GitHub (N = 500)")
caja(37, 50, 27, 14, "2. Detector\narchivos de contexto\nen la raíz")
caja(72, 50, 26, 14, "3. Extractor\nclon parcial\n+ git log")
flecha(29.8, 57, 36.2, 57)
flecha(64.8, 57, 71.2, 57)
# fila media: actor-crítico y análisis (derecha a izquierda)
caja(72, 25, 26, 14, "4a. Clasificador de\ntítulos (actor):\nlibro de códigos")
caja(37, 25, 27, 14, "4b. Crítico: clasif.\nde cuerpo + kappa\nde Cohen")
caja(2, 25, 27, 14, "5. Analizador\nmétricas RQ1–RQ3,\ntablas y figuras")
flecha(85, 49.2, 85, 39.8)
flecha(71.2, 32, 64.8, 32)
flecha(36.2, 32, 29.8, 32)
caja(37, 2, 27, 12, "Auditoría manual\nde los desacuerdos\n(autor)", estilo="--")
flecha(50.5, 24.2, 50.5, 14.8)
fig.tight_layout(pad=0.1)
fig.savefig(os.path.join(os.path.dirname(__file__), "..", "figuras", "fig_arquitectura.png"), dpi=300)
print("ok")

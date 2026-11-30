"""Ejecuta las etapas 1 (Recolector) y 2 (Detector) y guarda los datos en datos/."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from contextmining import recolector, detector  # noqa: E402

N = 500
MIN_ESTRELLAS = 1000
FECHA_ACTIVIDAD = "2026-05-25"  # últimos 6 meses
BASE = os.path.join(os.path.dirname(__file__), "..", "datos")

if __name__ == "__main__":
    ruta_repos = os.path.join(BASE, "repos.json")
    if os.path.exists(ruta_repos):
        repos = json.load(open(ruta_repos, encoding="utf-8"))
    else:
        repos = recolector.recolectar(N, MIN_ESTRELLAS, FECHA_ACTIVIDAD)
        json.dump(repos, open(ruta_repos, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("repos:", len(repos))
    archivos = detector.detectar(repos)
    json.dump(archivos, open(os.path.join(BASE, "archivos.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("archivos de contexto:", len(archivos),
          "repos con al menos uno:", len({a["repo"] for a in archivos}))

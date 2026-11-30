"""Etapa 3 (Extractor): historial de commits de cada archivo de contexto."""
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(__file__))
from contextmining import extractor  # noqa: E402

RAIZ = os.path.join(os.path.dirname(__file__), "..")
DESDE = "2025-01-01"
# los clones van fuera de OneDrive para no sincronizarlos
CLONES = os.environ.get("CLONES_DIR", os.path.join(RAIZ, "clones"))


def procesar(repo, archivos_repo):
    destino = os.path.join(CLONES, repo.replace("/", "__"))
    if not extractor.clonar(repo, destino, DESDE):
        return repo, None
    return repo, {a["formato"]: extractor.historial(destino, a["ruta"]) for a in archivos_repo}


if __name__ == "__main__":
    archivos = json.load(open(os.path.join(RAIZ, "datos", "archivos.json"), encoding="utf-8"))
    por_repo = {}
    for a in archivos:
        if not a["symlink"]:
            por_repo.setdefault(a["repo"], []).append(a)
    salida, fallidos = {}, []
    with ThreadPoolExecutor(8) as ex:
        futuros = [ex.submit(procesar, r, a) for r, a in por_repo.items()]
        for fut in as_completed(futuros):
            repo, hist = fut.result()
            if hist is None:
                fallidos.append(repo)
            else:
                salida[repo] = hist
            print("ok" if hist is not None else "FALLO", repo, flush=True)
    json.dump({"historial": salida, "fallidos": fallidos},
              open(os.path.join(RAIZ, "datos", "historial.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("repos con historial:", len(salida), "fallidos:", len(fallidos))

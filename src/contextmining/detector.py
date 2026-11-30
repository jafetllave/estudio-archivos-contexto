"""Etapa 2 del pipeline: Detector.

Comprueba, para cada repositorio, si existe alguno de los archivos de contexto
conocidos en la raíz (o en .github/). Usa raw.githubusercontent.com, que no
consume el límite de la API REST.
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import requests

# formato -> ruta en el repositorio
FORMATOS = {
    "AGENTS.md": "AGENTS.md",
    "CLAUDE.md": "CLAUDE.md",
    "GEMINI.md": "GEMINI.md",
    "copilot-instructions.md": ".github/copilot-instructions.md",
    ".cursorrules": ".cursorrules",
    ".windsurfrules": ".windsurfrules",
}
RAW = "https://raw.githubusercontent.com/{repo}/{rama}/{ruta}"


def es_archivo_valido(codigo: int, contenido: str) -> bool:
    """Un archivo cuenta si existe (200) y no está vacío."""
    return codigo == 200 and contenido.strip() != ""


def es_enlace_simbolico(contenido: str) -> bool:
    """raw devuelve el destino de un symlink como texto de una línea (p. ej. 'AGENTS.md')."""
    c = contenido.strip()
    return "\n" not in c and len(c) < 120 and c.lower().endswith((".md", "rules"))


def detectar_repo(repo: dict, sesion=None) -> list[dict]:
    sesion = sesion or requests.Session()
    hallados = []
    for formato, ruta in FORMATOS.items():
        url = RAW.format(repo=repo["repo"], rama=repo["rama"], ruta=ruta)
        try:
            r = sesion.get(url, timeout=30, headers={"User-Agent": "context-files-study"})
        except requests.RequestException:
            continue
        if es_archivo_valido(r.status_code, r.text):
            hallados.append({
                "repo": repo["repo"], "formato": formato, "ruta": ruta,
                "contenido": r.text, "symlink": es_enlace_simbolico(r.text),
            })
    return hallados


def detectar(repos: list[dict], hilos: int = 8) -> list[dict]:
    with ThreadPoolExecutor(hilos) as ex:
        resultados = ex.map(detectar_repo, repos)
    return [a for lista in resultados for a in lista]

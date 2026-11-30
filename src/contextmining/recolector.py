"""Etapa 1 del pipeline: Recolector.

Obtiene la muestra de repositorios con la API de búsqueda de GitHub.
Criterios (replicables): estrellas >= MIN_ESTRELLAS, sin forks, sin archivar,
con actividad (push) desde FECHA_ACTIVIDAD; ordenados por estrellas.
"""
from __future__ import annotations

import time
import requests

API = "https://api.github.com/search/repositories"
HEADERS = {"Accept": "application/vnd.github+json", "User-Agent": "context-files-study"}


def construir_consulta(min_estrellas: int, fecha_actividad: str) -> str:
    return f"stars:>={min_estrellas} pushed:>={fecha_actividad} fork:false archived:false"


def recolectar(n: int, min_estrellas: int, fecha_actividad: str, sesion=None) -> list[dict]:
    """Devuelve hasta n repositorios (máx. 1000 por límite de la API)."""
    sesion = sesion or requests.Session()
    q = construir_consulta(min_estrellas, fecha_actividad)
    repos: list[dict] = []
    pagina = 1
    while len(repos) < n and pagina <= 10:
        r = sesion.get(API, params={"q": q, "sort": "stars", "order": "desc",
                                    "per_page": 100, "page": pagina},
                       headers=HEADERS, timeout=30)
        if r.status_code == 403:  # límite de búsqueda sin token: 10 consultas/min
            time.sleep(65)
            continue
        r.raise_for_status()
        items = r.json().get("items", [])
        if not items:
            break
        for it in items:
            repos.append({
                "repo": it["full_name"],
                "estrellas": it["stargazers_count"],
                "lenguaje": it.get("language") or "Ninguno",
                "rama": it["default_branch"],
                "creado": it["created_at"],
                "ultimo_push": it["pushed_at"],
                "tamano_kb": it["size"],
            })
        pagina += 1
        time.sleep(7)
    return repos[:n]

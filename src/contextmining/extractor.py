"""Etapa 3 del pipeline: Extractor.

Obtiene el historial de commits de cada archivo de contexto mediante un clon
parcial de la rama principal (--bare --single-branch --no-tags
--filter=blob:none --shallow-since), sin gastar el límite de la API de GitHub.
"""
from __future__ import annotations

import os
import shutil
import subprocess

SEP = "\x1e"


def clonar(repo: str, destino: str, desde: str, limite_s: int = 300) -> bool:
    if os.path.isfile(os.path.join(destino, "HEAD")):
        ok = subprocess.run(["git", "-C", destino, "rev-parse", "--verify", "HEAD"],
                            capture_output=True).returncode == 0
        if ok:
            return True
        shutil.rmtree(destino, ignore_errors=True)  # clon incompleto
    url = f"https://github.com/{repo}.git"
    try:
        r = subprocess.run(["git", "clone", "--quiet", "--bare", "--single-branch", "--no-tags",
                            "--filter=blob:none", f"--shallow-since={desde}", url, destino],
                           capture_output=True, text=True, timeout=limite_s)
    except subprocess.TimeoutExpired:
        shutil.rmtree(destino, ignore_errors=True)
        return False
    return r.returncode == 0


def parsear_log(salida: str) -> list[dict]:
    """Convierte la salida de `git log --numstat` con separadores en commits."""
    commits = []
    for bloque in salida.split(SEP):
        bloque = bloque.strip("\n")
        if not bloque:
            continue
        lineas = bloque.split("\n")
        cab = lineas[0].split("\x1f")
        if len(cab) < 4:
            continue
        sha, fecha, autor, asunto = cab[0], cab[1], cab[2], cab[3]
        agregadas = eliminadas = 0
        for l in lineas[1:]:
            partes = l.split("\t")
            if len(partes) == 3 and partes[0].isdigit() and partes[1].isdigit():
                agregadas += int(partes[0])
                eliminadas += int(partes[1])
        commits.append({"sha": sha, "fecha": fecha, "autor": autor, "mensaje": asunto,
                        "agregadas": agregadas, "eliminadas": eliminadas})
    return commits


def _git(repo_git: str, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", repo_git, *args], capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=600)


def historial(repo_git: str, ruta: str) -> dict:
    """Commits que tocaron el archivo y si fue creado dentro de la ventana observada."""
    fmt = f"{SEP}%H\x1f%aI\x1f%an\x1f%s"
    # --raw no necesita los blobs: da los ids de cada versión del archivo, que se
    # descargan en una sola petición en vez de una por commit.
    raw = _git(repo_git, "log", "--raw", "--no-abbrev", "--format=", "HEAD", "--", ruta)
    oids = set()
    for linea in raw.stdout.splitlines():
        partes = linea.split()
        if len(partes) >= 4 and linea.startswith(":"):
            oids.update(o for o in partes[2:4] if set(o) != {"0"})
    oids = sorted(oids)
    for i in range(0, len(oids), 200):
        _git(repo_git, "-c", "fetch.negotiationAlgorithm=noop", "fetch", "-q", "origin",
             "--no-tags", "--no-write-fetch-head", "--filter=blob:none", *oids[i:i + 200])
    r = _git(repo_git, "log", "--numstat", f"--format={fmt}", "HEAD", "--", ruta)
    commits = parsear_log(r.stdout) if r.returncode == 0 else []
    alta = _git(repo_git, "log", "--diff-filter=A", "--format=%H", "HEAD", "--", ruta)
    creado_en_ventana = bool(alta.stdout.strip())
    return {"commits": commits, "creado_en_ventana": creado_en_ventana}

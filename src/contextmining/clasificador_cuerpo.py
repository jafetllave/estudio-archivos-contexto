"""Etapa 4b del pipeline: segundo clasificador (contraste del crítico).

Clasifica cada sección SOLO por el contenido de su cuerpo, sin mirar el título,
con un léxico propio para cada categoría del libro de códigos. Al no compartir
la fuente de información con el clasificador de títulos (etapa 4a), sirve como
segundo codificador independiente para medir el acuerdo (kappa de Cohen).
"""
from __future__ import annotations

import re

# Léxico del cuerpo: señales que aparecen en el texto de la sección.
LEXICO = {
    "Compilación y ejecución": [
        r"\b(npm|pnpm|yarn|bun|npx)\s+(run|install|i|dev|build|start)\b", r"\bpip install\b", r"\buv (sync|run)\b",
        r"\bcargo (build|run)\b", r"\bgo (build|run)\b", r"\bmake\b", r"\bdocker\b", r"\binstall\w*\b",
        r"\bbuild\w*\b", r"\bdev server\b", r"\bstart\w*\b", r"\bsetup\b", r"\bdeploy\w*\b", r"\bcommands?\b",
    ],
    "Pruebas": [
        r"\btests?\b", r"\btesting\b", r"\bpytest\b", r"\bjest\b", r"\bvitest\b", r"\bplaywright\b",
        r"\bcoverage\b", r"\be2e\b", r"\bassert\w*\b", r"\bspec\b", r"\bunit\b", r"\bintegration\b",
    ],
    "Estilo y convenciones": [
        r"\bstyle\b", r"\bnaming\b", r"\bformat\w*\b", r"\blint\w*\b", r"\bprettier\b", r"\beslint\b",
        r"\bruff\b", r"\bconvention\w*\b", r"\breadab\w*\b", r"\bprefer\w*\b", r"\bimports?\b",
        r"\bcomments?\b", r"\bheaders?\b", r"\bbest practices?\b", r"\bquality\b",
    ],
    "Arquitectura y estructura": [
        r"`[\w.\-]+/[\w./\-]*`", r"\bdirector(y|ies)\b", r"\bmodules?\b", r"\blayers?\b", r"\bcomponents?\b",
        r"\bfolders?\b", r"\barchitecture\b", r"\blives? in\b", r"\bholds?\b", r"\bpipelines?\b",
        r"\bmonorepo\b", r"\bentrypoints?\b", r"\binternals?\b",
    ],
    "Flujo Git y PR": [
        r"\bcommit\w*\b", r"\bpull requests?\b", r"\bPRs?\b", r"\bbranch\w*\b", r"\bmerge\w*\b",
        r"\breleases?\b", r"\bchangelog\b", r"\bCLA\b", r"\bcontribut\w*\b", r"\bmaintainers?\b",
    ],
    "Restricciones y seguridad": [
        r"\bnever\b", r"\bdo not\b", r"\bdon't\b", r"\bmust not\b", r"\bforbidden\b", r"\bavoid\w*\b",
        r"\bsecurity\b", r"\bsecrets?\b", r"\bcredentials?\b", r"\bmandatory\b", r"\bMUST\b",
        r"\bnon-negotiable\b",
    ],
    "Herramientas y dependencias": [
        r"\bdependenc\w*\b", r"\blibrar\w*\b", r"\brequires?\b", r"\bversion\b", r"\bpackage manager\b",
        r"\btoolchain\b", r"\bframeworks?\b", r"\btools?\b", r"\bplugins?\b", r"\bCLI\b",
    ],
    "Descripción del proyecto": [
        r"\bthis (is|repository|repo|project|file|document)\b", r"\bwelcome\b", r"\boverview\b",
        r"\bis an? \w+", r"\bprovides?\b", r"\bguidelines and instructions\b",
    ],
    "Documentación": [
        r"\bdocs?/", r"\bdocumentation\b", r"\bREADME\b", r"\bmdx\b", r"\bdocstrings?\b", r"\bguides?\b",
    ],
}
OTRO = "Otro"
_PATRONES = {c: [re.compile(p, re.I if p != r"\bMUST\b" and p != r"\bCLA\b" else 0) for p in ps]
             for c, ps in LEXICO.items()}


def puntajes(cuerpo: str) -> dict[str, int]:
    return {c: sum(len(p.findall(cuerpo)) for p in pats) for c, pats in _PATRONES.items()}


def clasificar_cuerpo(cuerpo: str) -> str:
    """Categoría con más señales en el cuerpo; sin señales -> Otro."""
    texto = cuerpo.strip()
    if not texto:
        return OTRO
    p = puntajes(texto)
    mejor = max(p, key=lambda c: (p[c], -list(LEXICO).index(c)))
    return mejor if p[mejor] > 0 else OTRO

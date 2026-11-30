"""Etapa 4 del pipeline: Clasificador (actor).

Divide cada archivo de contexto en secciones (encabezados Markdown) y asigna a
cada sección una categoría de contenido mediante reglas de palabras clave.
Las secciones con baja confianza se marcan para revisión (crítico/humano).
"""
from __future__ import annotations

import re

# Libro de códigos (codebook). El orden define la prioridad ante empates.
CATEGORIAS = {
    "Pruebas": ["test", "testing", "pytest", "jest", "vitest", "unit test", "e2e", "coverage", "prueba"],
    "Compilación y ejecución": ["build", "setup", "set up", "install", "installation", "running", "run", "commands",
                                "getting started", "development environment", "dev environment",
                                "quick start", "quickstart", "compile", "local development", "workflow commands"],
    "Estilo y convenciones": ["style", "convention", "format", "lint", "naming", "code quality",
                              "coding standard", "best practice", "guideline", "typescript", "patterns",
                              "code review guideline", "estilo"],
    "Arquitectura y estructura": ["architecture", "structure", "layout", "directory", "directories",
                                  "folder", "module", "component", "codebase", "design", "key files",
                                  "organization", "monorepo", "packages", "arquitectura"],
    "Flujo Git y PR": ["commit", "pull request", "pr", "branch", "git", "contributing",
                       "changelog", "release", "review process", "merge"],
    "Restricciones y seguridad": ["security", "do not", "don't", "never", "avoid", "restriction",
                                  "important", "boundaries", "permission", "secret", "safety", "warning",
                                  "must not", "caution", "gotcha", "pitfall"],
    "Herramientas y dependencias": ["dependenc", "tool", "stack", "librar", "package manager", "mcp",
                                    "framework", "tech stack", "environment variable", "api key"],
    "Descripción del proyecto": ["overview", "about", "introduction", "project", "purpose", "what is",
                                 "summary", "context", "description", "goal", "mission"],
    "Documentación": ["documentation", "docs", "docstring", "comment", "readme"],
}
OTRO = "Otro"
ENCABEZADO = re.compile(r"^(#{1,3})\s+(.+?)\s*#*\s*$")


def dividir_secciones(texto: str) -> list[dict]:
    """Divide el Markdown por encabezados de nivel 1-3. Sin encabezados -> 1 sección."""
    secciones, actual = [], {"titulo": "", "nivel": 0, "cuerpo": []}
    en_codigo = False
    for linea in texto.splitlines():
        if linea.strip().startswith("```"):
            en_codigo = not en_codigo
        m = None if en_codigo else ENCABEZADO.match(linea)
        if m:
            if actual["titulo"] or "".join(actual["cuerpo"]).strip():
                secciones.append(actual)
            actual = {"titulo": m.group(2).strip(), "nivel": len(m.group(1)), "cuerpo": []}
        else:
            actual["cuerpo"].append(linea)
    if actual["titulo"] or "".join(actual["cuerpo"]).strip():
        secciones.append(actual)
    for s in secciones:
        s["cuerpo"] = "\n".join(s["cuerpo"]).strip()
    return secciones


def _patron(clave: str) -> re.Pattern:
    """Coincidencia por palabra completa; las raíces (dependenc, librar) aceptan sufijos."""
    k = clave.strip()
    raiz = k in ("dependenc", "librar", "prs") or k.endswith(("ion", "ure"))
    borde = r"\b"
    return re.compile(borde + re.escape(k) + (r"\w*" if raiz else "s?" + borde), re.I)


_PATRONES = {c: [_patron(k) for k in claves] for c, claves in CATEGORIAS.items()}


def _coincidencias(texto: str) -> dict[str, int]:
    return {c: sum(len(p.findall(texto)) for p in pats) for c, pats in _PATRONES.items()}


def clasificar_seccion(titulo: str, cuerpo: str) -> tuple[str, str]:
    """Devuelve (categoría, confianza). Prioridad: título; si no, cuerpo."""
    en_titulo = {c: n for c, n in _coincidencias(titulo).items() if n}
    if en_titulo:
        orden = list(CATEGORIAS)
        mejor = max(en_titulo, key=lambda c: (en_titulo[c], -orden.index(c)))
        return mejor, "alta" if len(en_titulo) == 1 else "media"
    en_cuerpo = {c: n for c, n in _coincidencias(cuerpo[:1500]).items() if n}
    if en_cuerpo:
        mejor = max(en_cuerpo, key=en_cuerpo.get)
        return mejor, "baja"
    return OTRO, "baja"


PROHIBITIVO = re.compile(r"\b(never|do not|don't|must not|avoid|no se debe|nunca)\b", re.I)
PRESCRIPTIVO = re.compile(r"\b(must|always|should|ensure|make sure|use )\b", re.I)


def estilos_instruccion(texto: str) -> dict[str, bool]:
    """Detecta si el archivo contiene instrucciones prohibitivas o prescriptivas (cf. [1])."""
    return {"prohibitivo": bool(PROHIBITIVO.search(texto)),
            "prescriptivo": bool(PRESCRIPTIVO.search(texto))}

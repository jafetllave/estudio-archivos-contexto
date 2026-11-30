"""Crítico: compara las etiquetas del clasificador (actor) con las de un segundo
codificador independiente y calcula el acuerdo inter-codificador (kappa de Cohen).
Los desacuerdos se envían a revisión humana."""
from __future__ import annotations

from collections import Counter


def kappa_cohen(a: list[str], b: list[str]) -> float:
    if len(a) != len(b) or not a:
        raise ValueError("listas vacías o de distinto tamaño")
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def desacuerdos(ids: list, a: list[str], b: list[str]) -> list[tuple]:
    return [(i, x, y) for i, x, y in zip(ids, a, b) if x != y]


def tipo_cambio(agregadas: int, eliminadas: int, es_primero: bool) -> str:
    """Clasifica un commit sobre el archivo de contexto."""
    if es_primero:
        return "Creación"
    if agregadas == 0 and eliminadas == 0:
        return "Fusión u otro"
    if eliminadas == 0 or agregadas >= 2 * eliminadas:
        return "Ampliación"
    if agregadas == 0 or eliminadas >= 2 * agregadas:
        return "Reducción"
    return "Modificación"


MARCAS_AGENTE = ("[bot]", "copilot", "claude", "codex", "cursor", "devin", "jules", "gemini")


def es_autor_agente(autor: str, mensaje: str = "") -> bool:
    a = autor.lower()
    return any(m in a for m in MARCAS_AGENTE)

"""Demostración de la tubería sobre UN repositorio, en pocos segundos.

Uso:  python src/demo.py vercel/next.js
Ejecuta en vivo el Detector (etapa 2) y los dos clasificadores (etapas 4a y 4b)
sobre el repositorio indicado y muestra el resultado sección por sección.
"""
import os
import sys

import requests

sys.stdout.reconfigure(errors="replace")
sys.path.insert(0, os.path.dirname(__file__))
from contextmining import clasificador as cl, clasificador_cuerpo as cc, detector as de  # noqa: E402


def rama_principal(repo: str) -> str:
    r = requests.get(f"https://api.github.com/repos/{repo}", timeout=30,
                     headers={"User-Agent": "context-files-study"})
    r.raise_for_status()
    return r.json()["default_branch"]


def main(repo: str):
    print(f"\nRepositorio: {repo}")
    rama = rama_principal(repo)
    print(f"Rama principal: {rama}")
    print("\n[Etapa 2] Detector: buscando archivos de contexto en la raíz...")
    hallados = de.detectar_repo({"repo": repo, "rama": rama})
    if not hallados:
        print("  No tiene archivos de contexto.")
        return
    for a in hallados:
        tipo = f"puntero -> {a['contenido'].strip()}" if a["symlink"] else f"{len(a['contenido'].splitlines())} líneas"
        print(f"  - {a['formato']}: {tipo}")

    reales = [a for a in hallados if not a["symlink"]]
    for a in reales:
        secciones = cl.dividir_secciones(a["contenido"])
        print(f"\n[Etapas 4a y 4b] {a['formato']}: {len(secciones)} secciones")
        print(f"  {'Título':38} | {'A: por título':26} | {'B: por cuerpo':26} | ¿Coinciden?")
        print("  " + "-" * 110)
        acuerdos = 0
        for s in secciones:
            a_lab, conf = cl.clasificar_seccion(s["titulo"], s["cuerpo"])
            b_lab = cc.clasificar_cuerpo(s["cuerpo"])
            ok = a_lab == b_lab
            acuerdos += ok
            print(f"  {(s['titulo'] or '(sin título)')[:38]:38} | {a_lab[:26]:26} | {b_lab[:26]:26} | "
                  f"{'sí' if ok else 'NO'}")
        print(f"  Coincidencia: {acuerdos}/{len(secciones)} secciones")
        estilos = cl.estilos_instruccion(a["contenido"])
        print(f"  Instrucciones prohibitivas: {'sí' if estilos['prohibitivo'] else 'no'} | "
              f"prescriptivas: {'sí' if estilos['prescriptivo'] else 'no'}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "vercel/next.js")

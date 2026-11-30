# Estudio empírico de archivos de contexto para agentes de IA (AGENTS.md, CLAUDE.md)

Herramienta, datos y artículo del estudio
**"¿Cómo instruyen los desarrolladores a los agentes de IA? Adopción, contenido y mantenimiento de AGENTS.md y CLAUDE.md en GitHub"**
(Construcción de Software, Laboratorio B, UNSA, 2026-B). Autor: Jafet Martin Llave Aguilar.

## Arquitectura

Tubería de cinco etapas; cada una lee y escribe archivos en `datos/`:

| Etapa | Módulo | Qué hace |
|---|---|---|
| 1. Recolector | `src/contextmining/recolector.py` | API de búsqueda de GitHub: 500 repos con ≥ 1000 ★, sin forks ni archivados, con push desde 2026-05-25 |
| 2. Detector | `src/contextmining/detector.py` | Busca AGENTS.md, CLAUDE.md, GEMINI.md, .github/copilot-instructions.md, .cursorrules y .windsurfrules en la raíz |
| 3. Extractor | `src/contextmining/extractor.py` | Clon parcial (`--bare --single-branch --filter=blob:none --shallow-since=2025-01-01`) y `git log --numstat` |
| 4a. Clasificador de títulos (actor) | `src/contextmining/clasificador.py` | Divide en secciones y etiqueta por el encabezado con el libro de códigos (10 categorías) |
| 4b. Crítico | `src/contextmining/clasificador_cuerpo.py`, `src/contextmining/critico.py`, `src/etapa4b_kappa.py` | Clasificador de cuerpo independiente, kappa de Cohen, tipo de cambio y autoría de agentes |
| Auditoría | `src/hoja_revision_kappa.py` | Hoja de desacuerdos que el autor audita manualmente |
| 5. Analizador | `src/etapa4_5_clasificar_analizar.py` | Métricas RQ1–RQ3 y figuras |

## Demo rápida (un repositorio, pocos segundos)

```powershell
python src/demo.py vercel/next.js
```

Detecta los archivos de contexto del repositorio y clasifica cada sección con los dos clasificadores.

## Cómo reproducir

```powershell
pip install requests matplotlib python-docx openpyxl pytest
python -m pytest -q tests
python src/etapa1_2_recolectar_detectar.py
$env:CLONES_DIR = "C:\temp\clones"; python src/etapa3_historial.py
python src/etapa4_5_clasificar_analizar.py
python src/etapa4b_kappa.py
python src/hoja_revision_kappa.py            # genera la hoja de desacuerdos
python src/hoja_revision_kappa.py --resumir  # tras completar la columna "Autor"
python src/dibujar_arquitectura.py
python articulo/construir_articulo.py
```

## Datos (`datos/`)

- `repos.json` - muestra de 500 repositorios (fecha de consulta: 2026-11-25).
- `archivos.json` - archivos de contexto detectados con su contenido.
- `historial.json`, `historial_resumen.csv` - commits de cada archivo.
- `secciones.csv` - secciones clasificadas por el clasificador de títulos.
- `muestra_kappa.csv` - muestra de 100 secciones (semilla 42) con las etiquetas de ambos clasificadores.
- `kappa.json` - acuerdo entre clasificadores y resultado de la auditoría manual.
- `resultados.json` - todas las cifras que usa el artículo.

`REVISION_KAPPA_desacuerdos.xlsx` contiene los desacuerdos y la etiqueta final elegida por el autor.

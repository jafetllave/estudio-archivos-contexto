"""Texto del artículo. Citas como {clave}; cifras desde resultados.json (R) y kappa.json (K)."""

TITULO = ("¿Cómo instruyen los desarrolladores a los agentes de IA? Adopción, contenido y "
          "mantenimiento de AGENTS.md y CLAUDE.md en GitHub")
AUTOR = ["Jafet Martin Llave Aguilar",
         "Escuela Profesional de Ingeniería de Sistemas",
         "Universidad Nacional de San Agustín de Arequipa",
         "Arequipa, Perú",
         "jllaveag@unsa.edu.pe"]
REPO_URL = "https://github.com/jafetllave/estudio-archivos-contexto"

REFERENCIAS = {
    "hou": "X. Hou _et al._, “Large language models for software engineering: A systematic literature review,” _ACM Trans. Softw. Eng. Methodol._, vol. 33, no. 8, pp. 1–79, 2024, doi: 10.1145/3695988.",
    "swebench": "C. E. Jimenez _et al._, “SWE-bench: Can language models resolve real-world GitHub issues?,” in _Proc. Int. Conf. Learn. Represent. (ICLR)_, 2024, doi: 10.48550/arXiv.2310.06770.",
    "mohs": "S. Mohsenimofidi, M. Galster, C. Treude, and S. Baltes, “Context engineering for AI agents in open-source software,” in _Proc. 23rd Int. Conf. Mining Softw. Repositories (MSR)_, Rio de Janeiro, Brazil, 2026, pp. 194–198, doi: 10.1145/3793302.3793350.",
    "galsterconf": "M. Galster, S. Mohsenimofidi, J. L. Lulla, M. A. Abubakar, C. Treude, and S. Baltes, “Configuring agentic AI coding tools: An exploratory study,” in _Proc. 3rd ACM Int. Conf. AI-Powered Softw. (AIware)_, 2026, pp. 11–20, doi: 10.1145/3805760.3814887.",
    "galsterdata": "M. Galster _et al._, “A dataset of agentic AI coding tool configurations,” in _Proc. 3rd ACM Int. Conf. AI-Powered Softw. (AIware)_, 2026, pp. 314–322, doi: 10.1145/3805760.3814922.",
    "chat": "W. Chatlatanagulchai _et al._, “On the use of agentic coding manifests: An empirical study of Claude Code,” in _Lecture Notes in Computer Science_, vol. 16361. Cham, Switzerland: Springer, 2025, pp. 543–551, doi: 10.1007/978-3-032-12089-2_40.",
    "santos": "H. V. F. dos Santos, V. Costa, J. E. Montandon, and M. T. Valente, “Decoding the configuration of AI coding agents: Insights from Claude Code projects,” in _Proc. Int. Workshop Agentic Eng. (AGENT)_, 2026, pp. 63–67, doi: 10.1145/3786167.3788412.",
    "chond": "N. Chondamrongkul, W. Rueangsirarak, and P. Jakkaew, “Evolution context gap: An empirical study of agent manifests,” in _Proc. 23rd Int. Joint Conf. Comput. Sci. Softw. Eng. (JCSSE)_, 2026, pp. 369–374, doi: 10.1109/JCSSE68839.2026.11597070.",
    "denisov": "Y. Denisov-Blanch _et al._, “A few pages of Markdown: Committed AI configuration and lower quality cost after coding-agent adoption,” in _Proc. 41st IEEE/ACM Int. Conf. Automated Softw. Eng. (ASE)_, 2026, pp. 3176–3187, doi: 10.1145/3832783.3837546.",
    "arabat": "A. Arabat and M. Sayagh, “Toward instructions-as-code: Understanding the impact of instruction files on agentic pull requests,” in _Proc. 23rd Int. Conf. Mining Softw. Repositories (MSR)_, 2026, pp. 969–973, doi: 10.1145/3793302.3793601.",
    "kerbel": "P. Kerbel, M. Kerbel, V. Abramov, and L. Abramov, “Context inheritance: A Git-native architecture and pre-registered study of repository context for AI coding agents,” in _Proc. 1st Int. Workshop Agentic AI Next-Gener. Softw. Develop. (AgenticDev)_, 2026, pp. 12–20, doi: 10.1145/3843282.3844425.",
    "strauss": "M. C. Strauss and S. Schulze, “Why and when agentic pull requests are (not) accepted: An exploratory study,” in _Proc. 23rd Int. Conf. Mining Softw. Repositories (MSR)_, 2026, pp. 767–771, doi: 10.1145/3793302.3793571.",
    "gonzalez": "K. Gonzalez and M. El Mezouar, “When bots get the boot: Understanding pull request rejections in the era of AI coders,” in _Proc. 23rd Int. Conf. Mining Softw. Repositories (MSR)_, 2026, pp. 772–776, doi: 10.1145/3793302.3793572.",
    "ghaleb": "T. A. Ghaleb, “Fingerprinting AI coding agents on GitHub,” in _Proc. 23rd Int. Conf. Mining Softw. Repositories (MSR)_, 2026, pp. 822–826, doi: 10.1145/3793302.3793582.",
    "vaidh": "K. Vaidhyanathan and H. Muccini, “Software architecture for agentic AI: Challenges and way ahead,” in _Lecture Notes in Computer Science_, vol. 16991. Cham, Switzerland: Springer, 2026, pp. 83–98, doi: 10.1007/978-3-032-39143-8_10.",
    "react": "S. Yao _et al._, “ReAct: Synergizing reasoning and acting in language models,” in _Proc. Int. Conf. Learn. Represent. (ICLR)_, 2023, doi: 10.48550/arXiv.2210.03629.",
    "kalli": "E. Kalliamvakou, G. Gousios, K. Blincoe, L. Singer, D. M. German, and D. Damian, “The promises and perils of mining GitHub,” in _Proc. 11th Work. Conf. Mining Softw. Repositories (MSR)_, Hyderabad, India, 2014, pp. 92–101, doi: 10.1145/2597073.2597074.",
    "prana": "G. A. A. Prana, C. Treude, F. Thung, T. Atapattu, and D. Lo, “Categorizing the content of GitHub README files,” _Empirical Softw. Eng._, vol. 24, no. 3, pp. 1296–1327, 2019, doi: 10.1007/s10664-018-9660-3.",
    "cohen": "J. Cohen, “A coefficient of agreement for nominal scales,” _Educ. Psychol. Meas._, vol. 20, no. 1, pp. 37–46, 1960, doi: 10.1177/001316446002000104.",
    "landis": "J. R. Landis and G. G. Koch, “The measurement of observer agreement for categorical data,” _Biometrics_, vol. 33, no. 1, pp. 159–174, 1977, doi: 10.2307/2529310.",
    "wohlin": "C. Wohlin, P. Runeson, M. Höst, M. C. Ohlsson, B. Regnell, and A. Wesslén, _Experimentation in Software Engineering_. Berlin, Germany: Springer, 2012, doi: 10.1007/978-3-642-29044-2.",
}


def pct(a, b):
    return f"{100 * a / b:.1f}".replace(".", ",") + " %"


def num(x):
    if isinstance(x, float) and x.is_integer():
        x = int(x)
    if isinstance(x, int) and abs(x) >= 10000:
        return f"{x:,}".replace(",", " ")
    return f"{x}".replace(".", ",")


def construir(R, K):
    N = R["N"]
    con = R["repos_con_archivo"]
    fmt = dict(R["por_formato"])
    fpr = dict(R["formatos_por_repo"])
    multi = con - fpr.get(1, 0)
    reales = R["archivos_reales"]
    cats = {c: (n, p) for c, n, p in R["presencia_categoria"]}
    conf = dict(R["confianza"])
    t1, t2, t3 = R["adopcion_tercil"]
    leng = {l: (n, a) for l, n, a in R["adopcion_lenguaje"]}
    k = K["kappa"]
    apc = K["acuerdo_por_confianza"]
    tipos = dict(R["tipos_cambio"])
    tot_c = R["commits_total"]

    B = []
    B.append(("resumen",
              "Los agentes de IA para programación, como Claude Code, Codex o GitHub Copilot, leen archivos de "
              "contexto (AGENTS.md, CLAUDE.md, entre otros) que los desarrolladores escriben para indicarles cómo "
              f"compilar, probar y modificar un proyecto. Este trabajo analiza los {N} repositorios con más estrellas "
              "de GitHub con actividad en los últimos seis meses mediante una herramienta de minería construida como "
              "una tubería de cinco etapas con un esquema actor-crítico para clasificar el contenido. El "
              f"{num(R['pct_adopcion'])} % de los repositorios ya incluye al menos un archivo de contexto, AGENTS.md es "
              f"el formato más usado ({fmt.get('AGENTS.md', 0)} repositorios) y el {pct(multi, con)} de los que adoptan "
              "mantiene varios formatos a la vez, a menudo como punteros hacia AGENTS.md. Los archivos tienen una "
              f"mediana de {num(R['lineas_mediana'])} líneas y {num(R['secciones_mediana'])} secciones, y tratan sobre "
              "todo comandos de compilación, pruebas, flujo de Git y convenciones de código. "
              + contenido_rq3_resumen(R) +
              " Los resultados muestran que la adopción en proyectos populares es mucho mayor que la reportada en "
              "muestras generales y que estos archivos se mantienen como cualquier otro artefacto del código."))
    B.append(("claves", "agentes de IA, archivos de contexto, AGENTS.md, CLAUDE.md, ingeniería de contexto, "
                        "minería de repositorios, GitHub"))

    # I. INTRODUCCIÓN
    B.append(("h1", "Introducción"))
    B.append(("p",
              "Los modelos de lenguaje de gran tamaño (LLM) se usan hoy en casi todas las actividades de la ingeniería "
              "de software, desde la generación de código hasta las pruebas y el mantenimiento; una revisión "
              "sistemática reciente recopila cientos de estudios en esta línea [@hou]. El paso más reciente son los "
              "agentes de programación: sistemas que reciben una tarea, exploran el repositorio, editan archivos, "
              "ejecutan pruebas y proponen un pull request con poca intervención humana. Su evaluación con issues "
              "reales de GitHub, como en SWE-bench [@swebench], mostró que el desempeño del agente depende no solo del "
              "modelo, sino también de la información del proyecto que recibe."))
    B.append(("p",
              "Para dar esa información, las herramientas han propuesto archivos de contexto en Markdown que se "
              "guardan en el propio repositorio: CLAUDE.md para Claude Code, AGENTS.md como formato abierto "
              "compartido por varias herramientas, GEMINI.md, .github/copilot-instructions.md, entre otros. A "
              "diferencia del README, estos archivos están escritos para que un agente los lea en cada sesión. "
              "Mohsenimofidi _et al._ [@mohs] llamaron a esta práctica ingeniería de contexto y, en una muestra de "
              "10 000 repositorios, encontraron que solo 466 (5 %) tenían algún archivo de contexto y que no existe una "
              "estructura común para escribirlos."))
    B.append(("p",
              "Aún se sabe poco sobre cómo se mantienen estos archivos en el tiempo y si los proyectos más visibles, "
              "que suelen marcar las prácticas del ecosistema, los adoptan de forma distinta. Este trabajo responde "
              "tres preguntas de investigación:"))
    B.append(("lista", [
        "**RQ1 (Adopción):** ¿Qué proporción de los repositorios populares de GitHub incluye archivos de contexto y qué formatos predominan?",
        "**RQ2 (Contenido):** ¿Qué información incluyen los desarrolladores en estos archivos y cómo la organizan?",
        "**RQ3 (Mantenimiento):** ¿Con qué frecuencia se modifican estos archivos, qué tipo de cambios reciben y quién los realiza?",
    ]))
    B.append(("p",
              "Las contribuciones son: (i) una medición de adopción sobre una muestra definida y replicable de "
              f"{N} repositorios; (ii) una clasificación del contenido de {reales} archivos con un libro de códigos "
              "de diez categorías, contrastada con dos clasificadores independientes y auditada manualmente; (iii) un análisis del historial de commits de cada "
              "archivo; y (iv) una herramienta abierta de minería, diseñada como una tubería con un esquema "
              f"actor-crítico, disponible junto con los datos en {REPO_URL}."))

    # II. TRABAJOS RELACIONADOS
    B.append(("h1", "Trabajos relacionados"))
    B.append(("h2", "Adopción y configuración de herramientas agénticas"))
    B.append(("p",
              "Galster _et al._ [@galsterconf] identificaron ocho mecanismos de configuración en cinco herramientas y, "
              "en 2 853 repositorios, encontraron que los archivos de contexto dominan y que AGENTS.md se perfila como "
              "estándar interoperable. El mismo grupo publicó un conjunto de datos con 4 738 repositorios y 15 591 "
              "artefactos de configuración [@galsterdata]. Estos estudios usan muestras amplias de proyectos activos; "
              "el presente trabajo se centra en los proyectos más populares y añade el análisis de su historial."))
    B.append(("h2", "Contenido de los archivos de contexto"))
    B.append(("p",
              "Chatlatanagulchai _et al._ [@chat] analizaron 253 archivos CLAUDE.md y observaron jerarquías poco "
              "profundas, con un encabezado principal y varias subsecciones, dominadas por comandos operativos, notas "
              "de implementación y arquitectura. Dos Santos _et al._ [@santos] estudiaron 328 archivos de configuración "
              "de Claude Code y destacaron que se especifica con frecuencia la arquitectura que el agente debe seguir. "
              "Chondamrongkul _et al._ [@chond] clasificaron 80 manifiestos con tres LLM y encontraron que el flujo de "
              "trabajo aparece en el 96,2 % de ellos, mientras que el 73,8 % no contiene información sobre la "
              "evolución del software. La idea de clasificar secciones con un libro de códigos proviene del estudio "
              "de Prana _et al._ sobre archivos README [@prana]."))
    B.append(("h2", "Efectos sobre el trabajo de los agentes"))
    B.append(("p",
              "Denisov-Blanch _et al._ [@denisov] propusieron un modelo de madurez sobre 441 repositorios y reportaron "
              "que el 73,8 % de los artefactos de configuración se confirma una sola vez y no se modifica; además, los "
              "repositorios sin configuración mostraron cerca del doble de aumento de complejidad cognitiva tras "
              "adoptar agentes (+53 % frente a +27 %). Arabat y Sayagh [@arabat] compararon 15 549 pull requests de "
              "agentes en 148 proyectos antes y después de crear archivos de instrucciones: el 27,7 % de los "
              "proyectos aumentó su tasa de aceptación y el 26,35 % la redujo, por lo que el efecto no es uniforme. "
              "Kerbel _et al._ [@kerbel] mostraron en SWE-bench Verified que el contexto escrito por un modelo más capaz "
              "mejora en 26 puntos porcentuales la localización de errores de un agente más pequeño."))
    B.append(("h2", "Agentes en el flujo de pull requests"))
    B.append(("p",
              "Strauss y Schulze [@strauss] encontraron que los pull requests de agentes se aceptan más cuando son "
              "pequeños y los integradores responden rápido, y Gonzalez y El Mezouar [@gonzalez] observaron que los "
              "rechazados tienen más interacción, complejidad y cambios. Ghaleb [@ghaleb] logró identificar al agente "
              "autor de un pull request con un F1 de 97,2 % a partir de rasgos de los commits, lo que justifica usar "
              "el autor del commit como señal de participación de agentes, como se hace en la RQ3."))

    # III. DISEÑO DEL ESTUDIO
    B.append(("h1", "Diseño del estudio y herramienta"))
    B.append(("h2", "Selección de la muestra"))
    B.append(("p",
              f"Se consultó la API de búsqueda de GitHub el 25 de noviembre de 2026 con los criterios: al menos 1 000 "
              f"estrellas, sin forks, sin archivar y con al menos un push desde el 25 de mayo de 2026. Se tomaron los "
              f"N = {N} primeros resultados ordenados por estrellas (de {num(t3[0])} a {num(t1[1])} estrellas). "
              "Estos filtros siguen las recomendaciones de Kalliamvakou _et al._ [@kalli], que advierten que muchos "
              "repositorios de GitHub son personales, inactivos o copias."))
    B.append(("h2", "Arquitectura de la herramienta"))
    B.append(("p",
              "La herramienta se diseñó como una tubería de filtros (Fig. 1), arquitectura trabajada en los "
              "laboratorios del curso: cada etapa es un módulo independiente que lee y escribe archivos JSON o CSV, lo "
              "que permite repetir una etapa sin volver a ejecutar las anteriores. (1) El **Recolector** obtiene la "
              "muestra. (2) El **Detector** busca seis formatos en la raíz del repositorio (AGENTS.md, CLAUDE.md, "
              "GEMINI.md, .github/copilot-instructions.md, .cursorrules y .windsurfrules) mediante "
              "raw.githubusercontent.com; los archivos de una sola línea que solo apuntan a otro (por ejemplo, "
              "`@AGENTS.md`) se registran como punteros. (3) El **Extractor** hace un clon parcial de la rama principal "
              "(`--filter=blob:none`, desde el 1 de enero de 2025) y obtiene con `git log --numstat` los commits que "
              "tocaron cada archivo. (4) La clasificación sigue el patrón actor-crítico visto en sistemas agénticos "
              "[@react,vaidh]: el **Clasificador de títulos** (actor) etiqueta cada sección; el **Crítico** la "
              "vuelve a etiquetar con un **Clasificador de cuerpo** independiente, mide el acuerdo entre ambos y "
              "envía los desacuerdos a auditoría manual. (5) El **Analizador** calcula las métricas. La herramienta "
              "está escrita en Python y tiene 13 pruebas unitarias con pytest."))
    B.append(("figura", "figuras/fig_arquitectura.png", 3.3,
              "Arquitectura de la herramienta de minería: tubería de cinco etapas con clasificación actor-crítico."))
    B.append(("h2", "Clasificación del contenido"))
    B.append(("p",
              "Cada archivo se divide en secciones según sus encabezados de nivel 1 a 3, sin contar los que aparecen "
              "dentro de bloques de código. El libro de códigos tiene diez categorías inspiradas en "
              "[@chat,santos,prana]: descripción del proyecto, compilación y ejecución, pruebas, estilo y convenciones, arquitectura "
              "y estructura, flujo Git y PR, restricciones y seguridad, herramientas y dependencias, documentación y "
              "otro. Se implementaron dos clasificadores por reglas que usan fuentes de información distintas:"))
    B.append(("lista", [
        "**Clasificador de títulos (A):** asigna la categoría por palabras clave del encabezado (confianza alta si "
        "coincide una sola categoría y media si coinciden varias); si el título no coincide, recurre al cuerpo "
        "(confianza baja). Es el clasificador principal del estudio.",
        "**Clasificador de cuerpo (B):** ignora el título y cuenta señales del texto con un léxico propio por "
        "categoría, por ejemplo comandos como `npm run` o `cargo build`, rutas de carpetas, verbos como never o "
        "must y nombres de herramientas de prueba. Si el cuerpo está vacío o no tiene señales, asigna «Otro».",
    ]))
    B.append(("p",
              "Para medir la fiabilidad se tomó una muestra aleatoria de 100 secciones (semilla 42), se etiquetó con "
              "ambos clasificadores y se calculó el kappa de Cohen [@cohen]. Luego, el autor auditó manualmente cada "
              "desacuerdo, leyendo la sección completa y decidiendo qué etiqueta era la correcta o si correspondía "
              "otra categoría. Además, se marcó "
              "si cada archivo contiene instrucciones prohibitivas (never, do not, avoid) o prescriptivas (must, "
              "always, should), dos de los estilos descritos en [@mohs]."))
    B.append(("h2", "Análisis del mantenimiento"))
    B.append(("p",
              "Para cada archivo no puntero se registraron sus commits, las líneas agregadas y eliminadas y el autor. "
              "Cada commit se clasificó como creación, ampliación (se agrega al menos el doble de lo que se elimina), "
              "reducción (lo contrario) o modificación. Un commit se consideró hecho por un agente si su autor "
              "contiene marcas como [bot], copilot, claude, codex, cursor, devin o gemini [@ghaleb]."))

    # IV. RESULTADOS
    B.append(("h1", "Resultados"))
    B.append(("h2", "RQ1: Adopción"))
    B.append(("p",
              f"De los {N} repositorios, {con} ({num(R['pct_adopcion'])} %) contienen al menos un archivo de contexto, "
              f"con un total de {R['archivos']} archivos. La Fig. 2 muestra que AGENTS.md es el formato dominante "
              f"({fmt.get('AGENTS.md', 0)} repositorios), seguido de CLAUDE.md ({fmt.get('CLAUDE.md', 0)}) y "
              f"copilot-instructions.md ({fmt.get('copilot-instructions.md', 0)}); los formatos .cursorrules y "
              f".windsurfrules son casi inexistentes ({fmt.get('.cursorrules', 0)} y {fmt.get('.windsurfrules', 0)}). "
              f"El {pct(multi, con)} de los repositorios que adoptan tiene dos o más formatos, y "
              f"{R['agents_y_claude']} tienen a la vez AGENTS.md y CLAUDE.md. De los {R['archivos']} archivos, "
              f"{R['symlinks']} son punteros de una línea hacia otro archivo, casi siempre hacia AGENTS.md."))
    B.append(("figura", "figuras/fig_formatos.png", 3.2,
              f"Repositorios que contienen cada formato de archivo de contexto (N = {N})."))
    B.append(("p",
              f"La adopción crece con la popularidad: es del {pct(t1[3], t1[2])} en el tercio con más estrellas, del "
              f"{pct(t2[3], t2[2])} en el tercio medio y del {pct(t3[3], t3[2])} en el tercio inferior. Por lenguaje "
              "principal (Tabla I), destacan TypeScript y Go, mientras que los repositorios sin lenguaje (listas y "
              "documentación) casi no los usan."))
    filas = [["Lenguaje", "Repos", "Con archivo", "%"]]
    for l in ["TypeScript", "Go", "Python", "Rust", "C++", "JavaScript", "Shell", "Ninguno"]:
        if l in leng:
            n, a = leng[l]
            filas.append([l if l != "Ninguno" else "Sin lenguaje", n, a, pct(a, n).replace(" %", "")])
    B.append(("tabla", "Adopción por lenguaje principal (8 lenguajes más frecuentes)", filas, [1.0, 0.6, 0.8, 0.5]))
    B.append(("h2", "RQ2: Contenido"))
    B.append(("p",
              f"Los {reales} archivos no puntero tienen una mediana de {num(R['lineas_mediana'])} líneas (rango "
              f"intercuartil {R['lineas_p25_p75'][0]}–{R['lineas_p25_p75'][1]}; máximo {R['lineas_max']}) y "
              f"{num(R['secciones_mediana'])} secciones; solo {R['sin_encabezados']} no tienen encabezados. Se "
              f"clasificaron {R['total_secciones']} secciones. La Fig. 3 muestra el porcentaje de archivos que "
              "contiene cada categoría: compilación y ejecución, flujo Git y PR, pruebas, arquitectura y estilo "
              f"aparecen en más de la mitad de los archivos, mientras que la descripción del proyecto solo en el "
              f"{num(cats['Descripción del proyecto'][1])} %, lo que confirma que estos archivos no repiten el README "
              "sino que se enfocan en cómo trabajar en el código."))
    B.append(("figura", "figuras/fig_categorias.png", 3.2,
              "Porcentaje de archivos que contienen al menos una sección de cada categoría."))
    B.append(("p",
              f"El {num(R['pct_prohibitivo'])} % de los archivos incluye instrucciones prohibitivas y el "
              f"{num(R['pct_prescriptivo'])} % prescriptivas, y es común encontrar secciones dedicadas solo a lo que "
              "el agente no debe hacer (por ejemplo, «Never do» o «Non-negotiable rules»)."))
    B.append(("p",
              f"El acuerdo entre el clasificador de títulos y el de cuerpo fue κ = {num(k)} en la muestra (acuerdo "
              f"observado {int(round(K['acuerdo_observado'] * 100))} %) y κ = {num(K['kappa_todas_las_secciones'])} "
              f"sobre las {R['total_secciones']} secciones, un acuerdo moderado según Landis y Koch [@landis]. El "
              "desacuerdo más frecuente fue entre compilación y ejecución y arquitectura y estructura, porque muchas "
              "secciones mezclan comandos con rutas de carpetas. " + texto_auditoria(K)))

    B.append(("h2", "RQ3: Mantenimiento"))
    B.extend(contenido_rq3(R))

    # V. DISCUSIÓN
    B.append(("h1", "Discusión"))
    B.append(("p",
              f"La adopción observada ({num(R['pct_adopcion'])} %) es diez veces mayor que el 5 % reportado por "
              "[@mohs] en una muestra general, y crece con la popularidad. Una explicación es que los proyectos más "
              "visibles reciben más contribuciones de agentes y necesitan controlarlas; otra es el paso del tiempo, ya "
              "que AGENTS.md se ha consolidado como estándar común [@galsterconf]. Los archivos puntero muestran que "
              "los equipos prefieren una sola fuente de verdad en AGENTS.md y conectan a ella los formatos propios de "
              "cada herramienta."))
    B.append(("p",
              "El contenido coincide con lo descrito para CLAUDE.md [@chat] y para otros manifiestos [@chond]: domina la "
              "información operativa (comandos, pruebas, flujo Git) sobre la descripción del proyecto. "
              + contenido_rq3_discusion(R) +
              " Como los resultados de [@arabat] indican que tener un archivo no garantiza mejores pull requests, "
              "para los equipos la recomendación práctica es tratar el archivo de contexto como código: revisarlo en "
              "los pull requests, mantenerlo corto y actualizar los comandos cuando cambie el proyecto."))
    B.append(("h2", "Amenazas a la validez"))
    B.append(("p",
              "Siguiendo a Wohlin _et al._ [@wohlin]: (i) **Validez externa:** la muestra incluye solo los repositorios "
              "más populares, por lo que los resultados no se generalizan a todo GitHub. (ii) **Validez de "
              "constructo:** solo se buscaron seis formatos en la raíz; no se consideraron archivos en subcarpetas, "
              ".cursor/rules ni skills, lo que subestima la adopción. La detección de agentes por nombre de autor no "
              "identifica commits hechos por agentes bajo la cuenta de una persona. (iii) **Validez interna:** el "
              "clasificación por reglas tiene un acuerdo moderado y deja en «Otro» secciones muy específicas de cada "
              "proyecto, que aparecen en la mitad de los archivos; además, cuando el título no coincide, el "
              "clasificador de títulos también usa el cuerpo, por lo que ambos clasificadores no son del todo "
              "independientes en esas secciones. El historial se limita a commits desde 2025 en la rama principal, y "
              "se excluyeron 4 "
              "repositorios cuyo clon superó el tiempo límite. (iv) **Fiabilidad:** la "
              "herramienta, los datos y la muestra codificada están publicados para replicar el estudio."))

    # VI. CONCLUSIONES
    B.append(("h1", "Conclusiones y trabajo futuro"))
    B.append(("p",
              f"Este estudio analizó {N} repositorios populares de GitHub y encontró que la mitad ya usa archivos de "
              "contexto para instruir a los agentes de IA, que AGENTS.md es el formato más extendido y que su "
              "contenido se centra en cómo compilar, probar y contribuir. "
              + contenido_rq3_conclusion(R) +
              " Como trabajo futuro se propone mejorar la clasificación con un modelo entrenado sobre las secciones "
              "auditadas, incluir archivos en subcarpetas y relacionar los cambios del archivo de contexto con la "
              "aceptación de los pull requests de agentes."))
    return B, REFERENCIAS


def texto_auditoria(K):
    """Frase con el resultado de la auditoría del autor (solo si la hoja está completa)."""
    au = K.get("auditoria_autor")
    if not au or au["sin_revisar"] > 0:
        import warnings
        warnings.warn("La auditoría de desacuerdos no está completa: el artículo omite su resultado.")
        return ""
    d = au["revisadas"]
    otra = ("y en ningún caso fue necesaria una tercera categoría" if au["otra_categoria"] == 0
            else f"y en {au['otra_categoria']} correspondía otra categoría")
    return (f"En la auditoría manual de los {d} desacuerdos, la etiqueta correcta fue la del clasificador de "
            f"títulos en {au['a_favor_titulos']} casos ({pct(au['a_favor_titulos'], d)}) y la del clasificador de "
            f"cuerpo en {au['a_favor_cuerpo']}, {otra}. Esto respalda usar el clasificador de títulos como "
            "principal, aunque el de cuerpo aporta en las secciones cuyo título es poco descriptivo. Las etiquetas "
            "auditadas se publican con los datos.")


# ---------- textos de RQ3 (dependen de los datos) ----------
def contenido_rq3_resumen(R):
    return (f"En cuanto al mantenimiento, cada archivo acumula una mediana de {num(R['commits_mediana'])} commits, "
            f"solo el {num(R['pct_un_solo_commit'])} % no volvió a modificarse después de crearse y solo el "
            f"{num(R['pct_commits_agente'])} % de los commits lo firma una cuenta de agente.")


def _tipos(R):
    t = dict(R["tipos_cambio"])
    tot = R["commits_total"]
    orden = ["Creación", "Ampliación", "Modificación", "Reducción", "Fusión u otro"]
    return [(k, t.get(k, 0), pct(t.get(k, 0), tot)) for k in orden if t.get(k, 0)]


def contenido_rq3(R):
    B = []
    cpf = R["commits_por_formato_mediana"]
    meses = dict(R["creacion_por_mes"])
    pico = max(meses, key=meses.get)
    nombres = {"01": "enero", "02": "febrero", "03": "marzo", "04": "abril", "05": "mayo", "06": "junio",
               "07": "julio", "08": "agosto", "09": "septiembre", "10": "octubre", "11": "noviembre",
               "12": "diciembre"}
    pico_txt = f"{nombres[pico[5:]]} de {pico[:4]}"
    B.append(("p",
              f"Se obtuvo el historial de {R['archivos_con_historial']} archivos, con {num(R['commits_total'])} "
              f"commits en total; en {R['repos_fallidos_historial']} repositorios muy grandes el clon superó el tiempo "
              "límite y se excluyeron. La Fig. 4 muestra el mes de creación de cada archivo: la adopción despega a "
              f"partir de septiembre de 2025 y alcanza su máximo en {pico_txt} ({meses[pico]} archivos nuevos)."))
    B.append(("figura", "figuras/fig_creacion.png", 3.2,
              "Archivos de contexto creados por mes (desde enero de 2025)."))
    B.append(("p",
              f"Cada archivo tiene una mediana de {num(R['commits_mediana'])} commits (máximo {R['commits_max']}) y el "
              f"{num(R['pct_con_10_o_mas'])} % tiene diez o más. Por formato, la mediana es de "
              f"{num(cpf.get('AGENTS.md', 0))} commits para AGENTS.md, {num(cpf.get('CLAUDE.md', 0))} para CLAUDE.md y "
              f"{num(cpf.get('copilot-instructions.md', 0))} para copilot-instructions.md. Solo el "
              f"{num(R['pct_un_solo_commit'])} % de los archivos no se modificó después de crearse. Los cambios "
              f"llegan en ráfagas: el {num(R['pct_cambios_mismo_dia'])} % ocurre menos de un día después del "
              f"anterior y el {num(R['pct_cambios_semana'])} % dentro de la misma semana. La edad mediana de los "
              f"archivos es de {num(R['edad_mediana_dias'])} días y su último cambio fue, en mediana, hace "
              f"{num(R['dias_hasta_ultimo_cambio_mediana'])} días, por lo que siguen en uso activo."))
    filas = [["Tipo de cambio", "Commits", "%"]]
    for k, n, p in _tipos(R):
        filas.append([k, num(n), p.replace(" %", "")])
    B.append(("tabla", "Tipos de cambio en los commits sobre archivos de contexto", filas, [1.3, 0.7, 0.5]))
    t = dict(R["tipos_cambio"])
    B.append(("p",
              "La Tabla II muestra que casi todos los cambios agregan o reescriben instrucciones, mientras que las "
              f"reducciones son solo el {pct(t.get('Reducción', 0), R['commits_total'])}. Aun así, el tamaño actual "
              f"de un archivo es, en mediana, solo {num(R['crecimiento_mediano'])} veces su tamaño inicial: gran parte "
              "del trabajo consiste en corregir y actualizar instrucciones existentes, no solo en agregar nuevas. "
              "Solo el "
              f"{num(R['pct_commits_agente'])} % de los commits tiene como autor una cuenta identificable de agente "
              "o bot; el resto lo firman personas, aunque algunos pueden haberse generado con agentes bajo la cuenta "
              "del desarrollador [@ghaleb]."))
    return B


def contenido_rq3_discusion(R):
    p1 = num(R["pct_un_solo_commit"])
    if R["pct_un_solo_commit"] < 50:
        comp = (f"Sin embargo, a diferencia del patrón de «configurar y olvidar» reportado por [@denisov] (73,8 % de "
                f"artefactos con un solo commit), en los proyectos populares solo el {p1} % de los archivos no se "
                "vuelve a tocar: el archivo de contexto evoluciona junto con el código.")
    else:
        comp = (f"El {p1} % de archivos con un solo commit es coherente con el patrón de «configurar y olvidar» "
                "reportado por [@denisov], lo que sugiere que muchos archivos quedan desactualizados.")
    return comp


def contenido_rq3_conclusion(R):
    return (f"Además, estos archivos no son estáticos: tienen una mediana de {num(R['commits_mediana'])} commits, "
            "se corrigen en ráfagas y los mantienen sobre todo personas, por lo que deben revisarse como parte del "
            "mantenimiento del proyecto.")

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from contextmining import clasificador as cl  # noqa: E402
from contextmining import critico as cr  # noqa: E402
from contextmining import detector as de  # noqa: E402
from contextmining import extractor as ex  # noqa: E402


def test_dividir_secciones_ignora_encabezados_en_bloques_de_codigo():
    md = "# Setup\nnpm i\n```bash\n# no es encabezado\n```\n## Testing\nrun pytest\n"
    s = cl.dividir_secciones(md)
    assert [x["titulo"] for x in s] == ["Setup", "Testing"]


def test_archivo_sin_encabezados_es_una_seccion():
    assert len(cl.dividir_secciones("Always use tabs.\nNever commit secrets.")) == 1


def test_clasificar_por_titulo_con_confianza_alta():
    assert cl.clasificar_seccion("Testing", "") == ("Pruebas", "alta")
    assert cl.clasificar_seccion("Project Overview", "")[0] == "Descripción del proyecto"


def test_clasificar_por_cuerpo_es_confianza_baja():
    cat, conf = cl.clasificar_seccion("Notas", "Run pytest before every commit; coverage matters")
    assert conf == "baja" and cat in cl.CATEGORIAS


def test_sin_coincidencias_es_otro():
    assert cl.clasificar_seccion("Xyz", "abc") == (cl.OTRO, "baja")


def test_estilos_instruccion():
    e = cl.estilos_instruccion("You must use pnpm. Never edit generated files.")
    assert e == {"prohibitivo": True, "prescriptivo": True}


def test_kappa_perfecto_y_azar():
    assert cr.kappa_cohen(list("aabb"), list("aabb")) == 1.0
    assert abs(cr.kappa_cohen(list("abab"), list("aabb"))) < 1e-9


def test_tipo_cambio():
    assert cr.tipo_cambio(10, 0, True) == "Creación"
    assert cr.tipo_cambio(10, 1, False) == "Ampliación"
    assert cr.tipo_cambio(1, 10, False) == "Reducción"
    assert cr.tipo_cambio(5, 4, False) == "Modificación"


def test_autor_agente():
    assert cr.es_autor_agente("copilot-swe-agent[bot]")
    assert cr.es_autor_agente("Claude")
    assert not cr.es_autor_agente("Ana Pérez")


def test_detector_descarta_vacios_y_detecta_symlink():
    assert not de.es_archivo_valido(200, "   ")
    assert not de.es_archivo_valido(404, "x")
    assert de.es_enlace_simbolico("AGENTS.md")
    assert not de.es_enlace_simbolico("# Title\nlong text")


def test_parsear_log_numstat():
    salida = f"{ex.SEP}abc\x1f2026-01-01T00:00:00Z\x1fAna\x1fadd agents\n\n12\t3\tAGENTS.md\n"
    c = ex.parsear_log(salida)
    assert c[0]["sha"] == "abc" and c[0]["agregadas"] == 12 and c[0]["eliminadas"] == 3


from contextmining import clasificador_cuerpo as cc  # noqa: E402


def test_clasificador_cuerpo_ignora_titulo_y_usa_senales_del_texto():
    assert cc.clasificar_cuerpo("Run `pytest` and keep coverage above 80%. Add a test per bug.") == "Pruebas"
    assert cc.clasificar_cuerpo("Never commit secrets. Do not edit generated files.") == "Restricciones y seguridad"


def test_clasificador_cuerpo_vacio_es_otro():
    assert cc.clasificar_cuerpo("   ") == cc.OTRO
    assert cc.clasificar_cuerpo("xyz qwerty") == cc.OTRO

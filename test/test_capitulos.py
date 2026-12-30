from curso.libro.capitulos import dividir_en_capitulos

TEXTO = """I

Primer capítulo.

II

Segundo capítulo.

III

Tercer capítulo.
"""


def test_divide_en_tres_capitulos():
    capitulos = dividir_en_capitulos(TEXTO)

    assert len(capitulos) == 3
    assert capitulos[0] == "Primer capítulo."
    assert capitulos[-1] == "Tercer capítulo."
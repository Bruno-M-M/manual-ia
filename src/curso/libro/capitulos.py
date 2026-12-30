import re
from pathlib import Path

from curso.libro.config import CAPITULOS, ORIGINAL

# Marcas de página de algunas ediciones web, por ejemplo "—4→".
MARCA_PAGINA = re.compile(r"—\s*\d+\s*→")
# Palabras de navegación pegadas a la palabra siguiente, por ejemplo "ArribaAbajoAl señor".
NAVEGACION = re.compile(r"(?:Arriba|Abajo)+(?=[A-ZÁÉÍÓÚÑ¿¡—])")
# Un título de capítulo es una línea que solo contiene un número romano o arábigo.
TITULO_CAPITULO = re.compile(r"^[ \t]*([IVXLC]+|\d{1,3})[ \t]*\.?[ \t]*$", re.MULTILINE)


def limpiar(texto: str) -> str:
    """Quita residuos de la edición y normaliza espacios."""
    texto = MARCA_PAGINA.sub("", texto)
    texto = NAVEGACION.sub("", texto)
    texto = re.sub(r"[ \t]+\n", "\n", texto)   # espacios al final de línea
    texto = re.sub(r"\n{3,}", "\n\n", texto)   # varias líneas en blanco seguidas
    return texto.strip()


def dividir_en_capitulos(texto: str) -> list[str]:
    """Devuelve una lista con el texto de cada capítulo, en orden."""
    marcas = list(TITULO_CAPITULO.finditer(texto))
    capitulos = []
    for i, marca in enumerate(marcas):
        fin = marcas[i + 1].start() if i + 1 < len(marcas) else len(texto)
        capitulos.append(texto[marca.end():fin].strip())
    return capitulos


def guardar_capitulos(origen: Path = ORIGINAL, destino: Path = CAPITULOS) -> int:
    texto = limpiar(origen.read_text(encoding="utf-8"))
    capitulos = dividir_en_capitulos(texto)
    destino.mkdir(parents=True, exist_ok=True)
    for n, contenido in enumerate(capitulos, start=1):
        (destino / f"cap_{n:02d}.txt").write_text(contenido, encoding="utf-8")
    return len(capitulos)


if __name__ == "__main__":
    print(f"{guardar_capitulos()} capítulos guardados")
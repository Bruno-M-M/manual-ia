from curso.libro.config import CAPITULOS


def contar_palabras(texto: str) -> int:
    return len(texto.split())


if __name__ == "__main__":
    conteos = {}
    for ruta in sorted(CAPITULOS.glob("cap_*.txt")):
        texto = ruta.read_text(encoding="utf-8")
        conteos[ruta.name] = contar_palabras(texto)
        print(f"{ruta.name}: {conteos[ruta.name]} palabras")

    total = sum(conteos.values())
    print(f"Total: {total} palabras")
    mas_largo = max(conteos, key=conteos.get)
    print(f"Más largo: {mas_largo} ({conteos[mas_largo]} palabras)")
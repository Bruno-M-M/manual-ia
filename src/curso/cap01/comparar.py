from pathlib import Path

from curso.cap01.extraccion import dividir_en_partes, extraer
from curso.llm import crear_cliente

cliente = crear_cliente()
for n in (1, 2, 3):
    texto = Path(f"data/libro/capitulos/cap_{n:02d}.txt").read_text(encoding="utf-8")
    parte = dividir_en_partes(texto)[0]
    for con_ejemplo in (False, True):
        try:
            r = extraer(cliente, parte, con_ejemplo=con_ejemplo)
            print(f"cap {n}, ejemplo={con_ejemplo}: {[p.nombre for p in r.personajes]}")
        except RuntimeError as e:
            print(f"cap {n}, ejemplo={con_ejemplo}: {e}")
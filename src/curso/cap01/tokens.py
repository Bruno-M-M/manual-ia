from pathlib import Path
from curso.llm import Mensaje, crear_cliente

cliente = crear_cliente()
texto = Path("data/libro/capitulos/cap_01.txt").read_text(encoding="utf-8")
texto = " ".join(texto.split()[:2000])

r = cliente.chat([Mensaje("user", texto + "\n\nResponde solo: OK")], max_tokens=5)
palabras = len(texto.split())
print(f"Palabras: {palabras}")
print(f"Tokens de entrada: {r.tokens_entrada}")
print(f"Tokens por palabra: {r.tokens_entrada / palabras:.2f}")
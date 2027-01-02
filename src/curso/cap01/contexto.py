from pathlib import Path

from curso.llm import Mensaje, crear_cliente

cliente = crear_cliente()
caps = sorted(Path("data/libro/capitulos").glob("cap_*.txt"))[:6]
texto = "\n\n".join(c.read_text(encoding="utf-8") for c in caps)

pregunta = "¿Cuáles son las primeras diez palabras del texto entre <libro>?"
r = cliente.chat([Mensaje("user", f"<libro>\n{texto}\n</libro>\n\n{pregunta}")])

print("Inicio real:", " ".join(texto.split()[:10]))
print("Respuesta: ", r.texto)
print("Tokens de entrada reportados:", r.tokens_entrada)
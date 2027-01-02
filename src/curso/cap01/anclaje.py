from pathlib import Path

from curso.libro.config import TITULO
from curso.llm import Mensaje, crear_cliente

cliente = crear_cliente()

pregunta = f"En el libro «{TITULO}», ¿quién es Celedonio y qué relación tiene con Bismarck?"

print("SIN FUENTES:\n", cliente.chat([Mensaje("user", pregunta)]).texto)

texto = Path("data/libro/capitulos/cap_01.txt").read_text(encoding="utf-8")
texto = " ".join(texto.split()[:2000])  # para que quepa en la ventana
sistema = (
    "Responde solo con información del texto entre <fuente>. "
    "Si la respuesta no está ahí, responde exactamente: 'No aparece en la fuente.'"
)
r = cliente.chat([
    Mensaje("system", sistema),
    Mensaje("user", f"<fuente>\n{texto}\n</fuente>\n\n{pregunta}"),
])
print("CON FUENTE:\n", r.texto)
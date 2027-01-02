import json
from pathlib import Path

from curso.libro.config import PERSONAJE, TITULO
from curso.llm import Mensaje, crear_cliente

CAPS = Path("data/libro/capitulos")


def obtener_capitulo(numero: int) -> str:
    return (CAPS / f"cap_{numero:02d}.txt").read_text(encoding="utf-8")[:3000]


def contar_apariciones(nombre: str) -> dict[str, int]:
    conteo = {}
    for f in sorted(CAPS.glob("cap_*.txt")):
        n = f.read_text(encoding="utf-8").count(nombre)
        if n:
            conteo[f.stem] = n
    return conteo


HERRAMIENTAS = {
    "obtener_capitulo": obtener_capitulo,
    "contar_apariciones": contar_apariciones,
}

INSTRUCCIONES = """Herramientas disponibles:
- obtener_capitulo(numero: int): primeros 3000 caracteres del capítulo.
- contar_apariciones(nombre: str): veces que aparece un nombre en cada capítulo.
En cada turno responde SOLO un JSON con una de estas formas:
{"herramienta": "<nombre>", "argumentos": {...}}
{"respuesta": "<respuesta final en español>"}"""

SISTEMA = f"Respondes preguntas sobre el libro «{TITULO}» usando herramientas.\n" + INSTRUCCIONES


def preguntar(pregunta: str, max_pasos: int = 5) -> str:
    cliente = crear_cliente()
    mensajes = [Mensaje("system", SISTEMA), Mensaje("user", pregunta)]
    for paso in range(1, max_pasos + 1):
        r = cliente.chat(mensajes)
        try:
            accion = json.loads(r.texto[r.texto.find("{") : r.texto.rfind("}") + 1])
            if "respuesta" in accion:
                return accion["respuesta"]
            nombre, args = accion.get("herramienta"), accion.get("argumentos", {})
            if nombre in HERRAMIENTAS:
                resultado = HERRAMIENTAS[nombre](**args)
            else:
                resultado = f"Error: la herramienta '{nombre}' no existe"
            print(f"[paso {paso}] {nombre}({args})")
        except (ValueError, TypeError, OSError) as e:
            resultado = f"Error: {e}. Responde solo con el JSON pedido."
            print(f"[paso {paso}] {resultado}")
        mensajes += [
            Mensaje("assistant", r.texto),
            Mensaje("user", f"Resultado: {json.dumps(resultado, ensure_ascii=False)}"),
        ]
    return "Sin respuesta tras el máximo de pasos."


if __name__ == "__main__":
    print(preguntar(f"¿En qué capítulo se menciona más a {PERSONAJE}?"))
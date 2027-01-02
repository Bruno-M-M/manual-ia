import gradio as gr

from curso.cap01.agente import preguntar
from curso.libro.config import PERSONAJE, TITULO


def responder(mensaje: str, historial) -> str:
    # Cada pregunta es independiente: el historial se ignora (ver P1.6).
    return preguntar(mensaje)


gr.ChatInterface(
    fn=responder,
    title=f"Asistente de «{TITULO}»",
    description="Agente del capítulo 1: lee y busca en el libro con herramientas.",
    examples=[
        f"¿En qué capítulo se menciona más a {PERSONAJE}?",
        "¿De qué trata el comienzo del capítulo 3?",
    ],
).launch()
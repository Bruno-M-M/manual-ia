from curso.llm import Mensaje, Respuesta


class FakeLLMClient:
    def __init__(self, respuestas: list[str]):
        self._respuestas = list(respuestas)

    def chat(self, mensajes, *, temperatura=0.0, max_tokens=1024) -> Respuesta:
        texto = self._respuestas.pop(0)
        return Respuesta(
            texto=texto,
            modelo="falso",
            tokens_entrada=None,
            tokens_salida=None,
        )


def test_devuelve_las_respuestas_en_orden():
    cliente = FakeLLMClient(["hola", "chao"])
    pregunta = [Mensaje("user", "cualquier cosa")]

    assert cliente.chat(pregunta).texto == "hola"
    assert cliente.chat(pregunta).texto == "chao"
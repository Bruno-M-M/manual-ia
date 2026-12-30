import anthropic

from .base import Mensaje, Respuesta


class AnthropicClient:
    def __init__(self, modelo: str, api_key: str):
        self._cliente = anthropic.Anthropic(api_key=api_key)
        self._modelo = modelo

    def chat(self, mensajes, *, temperatura=0.0, max_tokens=1024) -> Respuesta:
        sistema = "\n\n".join(m.contenido for m in mensajes if m.rol == "system")
        conversacion = [
            {"role": m.rol, "content": m.contenido} for m in mensajes if m.rol != "system"
        ]
        extra = {"system": sistema} if sistema else {}
        r = self._cliente.messages.create(
            model=self._modelo,
            messages=conversacion,
            temperature=temperatura,
            max_tokens=max_tokens,
            **extra,
        )
        texto = "".join(b.text for b in r.content if b.type == "text")
        return Respuesta(
            texto=texto,
            modelo=r.model,
            tokens_entrada=r.usage.input_tokens,
            tokens_salida=r.usage.output_tokens,
        )
from openai import OpenAI

from .base import Mensaje, Respuesta


class OpenAICompatibleClient:
    def __init__(self, modelo: str, base_url: str | None = None, api_key: str | None = None):
        # Ollama no exige clave, pero la librería requiere un valor.
        self._cliente = OpenAI(base_url=base_url, api_key=api_key or "no-requerida")
        self._modelo = modelo

    def chat(self, mensajes, *, temperatura=0.0, max_tokens=1024) -> Respuesta:
        r = self._cliente.chat.completions.create(
            model=self._modelo,
            messages=[{"role": m.rol, "content": m.contenido} for m in mensajes],
            temperature=temperatura,
            max_tokens=max_tokens,
        )
        uso = r.usage
        return Respuesta(
            texto=r.choices[0].message.content or "",
            modelo=r.model,
            tokens_entrada=uso.prompt_tokens if uso else None,
            tokens_salida=uso.completion_tokens if uso else None,
        )
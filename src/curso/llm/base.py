from dataclasses import dataclass
from typing import Literal, Protocol

Rol = Literal["system", "user", "assistant"]


@dataclass(frozen=True)
class Mensaje:
    rol: Rol
    contenido: str


@dataclass(frozen=True)
class Respuesta:
    texto: str
    modelo: str
    tokens_entrada: int | None
    tokens_salida: int | None


class LLMClient(Protocol):
    def chat(
        self,
        mensajes: list[Mensaje],
        *,
        temperatura: float = 0.0,
        max_tokens: int = 1024,
    ) -> Respuesta: ...
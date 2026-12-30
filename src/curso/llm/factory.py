import os

from dotenv import load_dotenv

from .anthropic_client import AnthropicClient
from .base import LLMClient
from .openai_compat import OpenAICompatibleClient


def crear_cliente() -> LLMClient:
    load_dotenv()
    proveedor = os.getenv("LLM_PROVIDER", "ollama")
    modelo = os.environ["LLM_MODEL"]

    match proveedor:
        case "ollama":
            url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1")
            return OpenAICompatibleClient(modelo, base_url=url)
        case "openai":
            return OpenAICompatibleClient(modelo, api_key=os.environ["OPENAI_API_KEY"])
        case "anthropic":
            return AnthropicClient(modelo, api_key=os.environ["ANTHROPIC_API_KEY"])
        case _:
            raise ValueError(f"Proveedor no soportado: {proveedor}")
import json
import os
from pathlib import Path

from dotenv import load_dotenv
from ollama import Client

from curso.cap01.extraccion import SISTEMA, ExtraccionCapitulo, dividir_en_partes

load_dotenv()
cliente = Client(host="http://localhost:11434")
esquema = ExtraccionCapitulo.model_json_schema()
texto = Path("data/libro/capitulos/cap_01.txt").read_text(encoding="utf-8")
texto = dividir_en_partes(texto)[0]

r = cliente.chat(
    model=os.environ["LLM_MODEL"],
    messages=[
        {"role": "system", "content": SISTEMA.format(esquema=json.dumps(esquema, ensure_ascii=False))},
        {"role": "user", "content": f"<capitulo>\n{texto}\n</capitulo>"},
    ],
    format=esquema,
    options={"temperature": 0, "num_ctx": 8192},
)
resultado = ExtraccionCapitulo.model_validate_json(r.message.content)
print(resultado.model_dump_json(indent=2))
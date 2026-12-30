import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

TITULO = os.getenv("LIBRO_TITULO", "el libro")
PERSONAJE = os.getenv("LIBRO_PERSONAJE", "el protagonista")
ORIGINAL = Path("data/libro/original/la-regenta.txt")
CAPITULOS = Path("data/libro/capitulos")
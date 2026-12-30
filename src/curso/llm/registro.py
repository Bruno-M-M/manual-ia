import csv
import time
from datetime import datetime
from pathlib import Path


class ClienteConRegistro:
    def __init__(self, cliente, ruta="data/uso.csv"):
        self._cliente = cliente
        self._ruta = Path(ruta)

    def chat(self, mensajes, *, temperatura=0.0, max_tokens=1024):
        inicio = time.perf_counter()
        r = self._cliente.chat(
            mensajes, temperatura=temperatura, max_tokens=max_tokens
        )
        segundos = time.perf_counter() - inicio

        self._ruta.parent.mkdir(parents=True, exist_ok=True)
        es_nuevo = not self._ruta.exists()
        with self._ruta.open("a", newline="", encoding="utf-8") as f:
            escritor = csv.writer(f)
            if es_nuevo:
                escritor.writerow(["fecha", "modelo", "tokens_entrada", "tokens_salida", "segundos"])
            escritor.writerow([
                datetime.now().isoformat(timespec="seconds"),
                r.modelo,
                r.tokens_entrada,
                r.tokens_salida,
                round(segundos, 2),
            ])
        return r
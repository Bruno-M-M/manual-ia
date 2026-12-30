import time

class ClienteConReintentos:
    def __init__(self, cliente, esperar=time.sleep):
        self._cliente = cliente
        self._esperar = esperar

    def chat(self, mensajes, *, temperatura=0.0, max_tokens=1024):
        for pausa in [1, 2, 4]:
            try:
                return self._cliente.chat(
                    mensajes, temperatura= temperatura, max_tokens=max_tokens
                )
            except Exception:
                self._esperar(pausa)
        return self._cliente.chat(
            mensajes, temperatura=temperatura, max_tokens=max_tokens
        )
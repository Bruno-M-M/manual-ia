import pytest

from curso.llm import Respuesta
from curso.llm.reintentos import ClienteConReintentos


class ClienteQueFalla:
    def __init__(self, fallos):
        self.fallos = fallos
        self.llamadas = 0

    def chat(self, mensajes, *, temperatura=0.0, max_tokens=1024):
        self.llamadas += 1
        if self.llamadas <= self.fallos:
            raise ConnectionError("sin conexión")
        return Respuesta("ok", "falso", None, None)


def test_responde_despues_de_dos_fallos():
    esperas = []
    cliente = ClienteConReintentos(ClienteQueFalla(2), esperar=esperas.append)

    assert cliente.chat([]).texto == "ok"
    assert esperas == [1, 2]


def test_se_rinde_despues_de_tres_reintentos():
    esperas = []
    falla = ClienteQueFalla(10)
    cliente = ClienteConReintentos(falla, esperar=esperas.append)

    with pytest.raises(ConnectionError):
        cliente.chat([])
    assert falla.llamadas == 4
    assert esperas == [1, 2, 4]
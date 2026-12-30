from curso.llm.registro import ClienteConRegistro
from test_fake_cliente import FakeLLMClient


def test_registra_una_fila_por_llamada(tmp_path):
    ruta = tmp_path / "uso.csv"
    cliente = ClienteConRegistro(FakeLLMClient(["a", "b"]), ruta)

    cliente.chat([])
    cliente.chat([])

    lineas = ruta.read_text(encoding="utf-8").splitlines()
    assert len(lineas) == 3
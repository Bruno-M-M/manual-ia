from curso.llm import Mensaje, crear_cliente

cliente = crear_cliente()

# dos llamadas independientes
cliente.chat([Mensaje("user", "Me llamo Ana.")])
r = cliente.chat([Mensaje("user", "¿Cómo me llamo?")])
print("Sin historial:", r.texto)

# una llamada con el historial
historial = [
    Mensaje("user", "Me llamo Ana."),
    Mensaje("assistant", "Mucho gusto, Ana."),
    Mensaje("user", "¿Cómo me llamo?"),
]
print("Con historial:", cliente.chat(historial).texto)
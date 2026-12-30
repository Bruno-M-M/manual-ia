from curso.llm import Mensaje, crear_cliente

cliente = crear_cliente()
r = cliente.chat([
    Mensaje("system", "Respondes en español, en una sola oración."),
    Mensaje("user", "¿Qué es una novela realista?"),
])
print(r.texto)
print(f"[{r.modelo}] entrada={r.tokens_entrada} salida={r.tokens_salida}")
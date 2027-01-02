from curso.llm import Mensaje, crear_cliente

cliente = crear_cliente()
prompt = [Mensaje("user", "Inventa un nombre para una hacienda chilena del siglo XIX. Solo el nombre.")]

for t in (0.0, 1.0):
    nombres = [cliente.chat(prompt, temperatura=t, max_tokens=20).texto.strip() for _ in range(5)]
    print(f"temperatura={t}: {nombres}")
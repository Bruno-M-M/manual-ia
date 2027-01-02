# Resultados

## G1.1: Contar tokens
- Modelo: qwen3:4b-instruct
- Muestra: primeras 2000 palabras del capítulo 1 de La Regenta
- Tokens de entrada: 3581
- Tokens por palabra: 1.79

El capítulo completo (21561 tokens) no cabe en la ventana de 8192.

## G1.2: Temperatura
- 0.0: cuatro veces "Hacienda El Encanto" y una "Hacienda El Almendro"
- 1.0: cinco nombres distintos
- Conclusión: con 0 las respuestas son casi repetibles; con 1 varían.

## G1.3: Memoria
- Sin historial: no sabe mi nombre (responde con el suyo, Qwen).
- Con historial: responde "Ana".
- Conclusión: el modelo no recuerda; el programa reenvía los mensajes.

## G1.4: Exceder el contexto
- Con 2000 palabras (3602 tokens) cabe. Pedí 10 palabras y devolvió solo 6.
- Con 6 capítulos: error, pide 88369 tokens y la ventana es de 8192.
- Diferencia con la guía: Ollama no recortó en silencio, dio error.
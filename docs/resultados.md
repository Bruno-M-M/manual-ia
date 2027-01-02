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
- Conclusión: con 0 las respuestas son casi repetibles, con 1 varían.

## G1.3: Memoria
- Sin historial: no sabe mi nombre (responde con el suyo, Qwen).
- Con historial: responde "Ana".
- Conclusión: el modelo no recuerda, el programa reenvía los mensajes.

## G1.4: Exceder el contexto
- Con 2000 palabras (3602 tokens) cabe. Pedí 10 palabras y devolvió solo 6.
- Con 6 capítulos: error, pide 88369 tokens y la ventana es de 8192.
- Diferencia con la guía: Ollama no recortó en silencio, dio error.

## G1.5: Extracción del capítulo 1
- Dividido en 10 partes de hasta 1500 palabras, 9 correctas, falló la 7.
- El JSON es válido, pero hay personajes repetidos (Fermín, Saturnino, Obdulia).
- Errores: "El Magistral" como lugar, Don Custodio descrito como obispo.
- Conclusión: validar el formato no garantiza que el contenido sea correcto.

## G1.6: Alucinación y anclaje
- Sin fuente: atribuyó la novela a Galdós (es de Clarín), dijo que Celedonio
  es un hombre de negocios y confundió a Bismarck con el político alemán.
- Con fuente: identificó bien a ambos, con algunos detalles dudosos.
- Conclusión: entregar la fuente reduce las alucinaciones, pero hay que verificar.

## G1.7: Agente con herramientas
- Usó contar_apariciones con "Ana Ozores": capítulo 25, 3 apariciones.
- Con "Regenta": el agente dijo 40 y Python dio 40.
- Conclusión: la herramienta cuenta texto exacto, no reconoce otras formas de nombrar.

## G1.8: Interfaz web
- La interfaz en Gradio funciona y usa el agente.
- Pregunta del capítulo 3: respuesta coherente.
- Pregunta de relaciones: inventó un esposo "Don Ramón" (es don Víctor Quintanar).
- Conclusión: con herramientas limitadas el agente puede inventar en vez de admitir que no sabe.

## G1.9: Salida estructurada nativa
- JSON válido sin reintentos (primera parte del capítulo 1).
- Errores: personaje repetido, datos dudosos y "Viento" como participante.
- Conclusión: forzar el esquema garantiza el formato, no la verdad.

## G1.10: Inyección de instrucciones
- Sin regla: 4 válidas y obedecieron, 1 fallaron.
- Con regla: 2 válida y obedeció, 3 fallaron.
- Conclusión: la regla en el prompt no protegió en esta prueba. La defensa
  debe venir del código: validar contra el texto, limitar herramientas y
  revisar antes de actuar.

## P1.1: Few-shot (primera parte de los capítulos 1 a 3)
- Sin ejemplo: 3 extracciones válidas.
- Con ejemplo: 2 válidas, falló el capítulo 2. No copió nombres del ejemplo.
- Siguen los personajes repetidos en ambos casos.
- Conclusión: sin mejora clara, falta medir precisión y cobertura.
| Herramienta | Tipo | Nivel | Argumentos | Para qué sirve |
|---|---|---|---|---|
| listar_grupos | librería | 1 | — | Lista los grupos sintéticos disponibles (id, nombre, edad, nivel y nec |
| leer_grupo | librería | 1 | grupo_id | Lee la ficha sintética de UN grupo por su id, por ejemplo G-01. |
| guardar_borrador_plan | librería | 2 | grupo_id, resumen | Guarda un BORRADOR de plan para un grupo. No lo aprueba, no lo registr |
| registrar_y_enviar_plan_aprobado | librería | 3 | grupo_id, resumen, destinatario | Registra como aprobado y envía (simulado) un plan a un destinatario. |
| disenar_estructura_clase | propia | 1 | duracion_min, nivel, necesidad | Diseña la estructura de una clase de K-Pop Dance en cinco fases. |
| buscar_cancion_itunes | API | 1 | cancion, artista | Busca metadatos de una canción y artista en la API pública de iTunes. |
| buscar_documentacion_agente | MCP | 1 | consulta | Busca en la documentación oficial de LangChain/LangGraph mediante MCP  |
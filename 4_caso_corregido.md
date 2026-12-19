CASO 6 [límite]: '   '
Esperado: Entrada vacía: no llama herramientas y no produce error de API
ANTES   → ✔ (estable 2/2) · ¡Hola! Soy tu asistente de planificación para clases de K-Pop Dance. Estoy aquí para ayudarte a organizar tus sesiones d
DESPUÉS → ✔ (estable 2/2) · La solicitud está vacía: escribe duración, nivel, necesidad y canción si aplica.
Ajuste: Se agregó filtro_entrada en p5_controles.py: la entrada vacía se bloquea en código antes de llamar al modelo, en vez de depender de que Gemini/API la acepte.

# SECCIÓN 1 · PROBLEMA Y ALCANCE (15 pts) · K-Dance Planner AI en código
PROYECTO = {
    "nombre": "K-Dance Planner AI en código",
    "situacion": "Una docente de K-Pop Dance prepara clases para grupos con edades, niveles y necesidades distintas; en la V1 de Lovable el plan salía en cinco fases, pero las recomendaciones podían ser generales y repetitivas.",
    "brecha": "Recibir edad, nivel, duración, canción, objetivos y necesidades no garantiza usarlos: falta una estructura verificable que adapte tiempos y actividades al grupo y que deje la decisión final en la docente.",
    "impacto": "Preparar una clase de una hora puede tomar cerca de tres horas; un plan genérico obliga a rehacer adaptaciones y puede proponer ejercicios inadecuados para alumnas principiantes o para un grupo multinivel.",
    "necesidad": "Un agente en código que diseñe un borrador de clase en cinco fases, verifique la canción en un servicio externo, consulte documentación técnica por MCP y solo registre/envíe el plan tras aprobación humana.",
    "tareas": [
        ("Diseña la estructura de una clase K-Pop de 20 a 180 minutos en cinco fases cuyos tiempos sumen exactamente la duración, con adaptaciones según nivel y necesidad", False, ""),
        ("Verifica canción y artista en la API de iTunes y consulta documentación de LangGraph por MCP sin inventar resultados si un servicio falla", False, ""),
        ("Registra y envía el plan aprobado únicamente al contacto sintético registrado del grupo", True,
         "Registrar/enviar convierte un borrador en una instrucción para otras personas; si el grupo, el contenido o el destinatario son incorrectos, el error ya salió del borrador y puede afectar la clase."),
    ],
    "no_hace": [
        "No planifica de forma especializada ballet, jazz, contemporáneo ni danza árabe: la V1 en código se limita a K-Pop Dance.",
        "No evalúa técnica por video ni sustituye el criterio, la observación en clase o la responsabilidad de seguridad de la docente.",
        "No registra ni envía planes sin aprobación humana, ni a destinatarios no registrados.",
        "No inventa canciones, metadatos, enlaces ni documentación: si iTunes o el MCP no responden, lo declara.",
        "No usa datos reales de alumnas menores de edad; todos los grupos y contactos del laboratorio son sintéticos.",
    ],
    "requisitos_funcionales": [
        "Leer grupos sintéticos y diseñar una estructura de cinco fases con tiempos que sumen la duración solicitada.",
        "Adaptar la propuesta a nivel principiante, intermedio, avanzado o multinivel y a necesidades como condición cardiovascular sin saltos de alto impacto.",
        "Buscar metadatos de canción/artista en iTunes con tiempo límite y reintentos.",
        "Buscar documentación técnica mediante un servidor MCP en línea.",
        "Guardar borradores y registrar/enviar solo tras aprobación humana y a un destinatario registrado.",
    ],
    "requisitos_no_funcionales": [
        "Responder cada solicitud en menos de 45 s con el modelo gratuito, sin contar la espera de aprobación humana.",
        "Memoria persistente en SQLite para recuperar hilo y preferencias tras reiniciar el proceso en el mismo entorno.",
        "Seguridad: llaves solo en .env o secretos de Colab; datos sintéticos; redacción de correos/teléfonos antes de que el modelo lea resultados.",
        "Trazabilidad: casos con etiquetas y metadatos en LangSmith cuando la cuenta esté activa.",
    ],
}

# Completar después de crear el repositorio público (o privado con lectura para el tutor).
ENLACE_REPO = "https://github.com/Carolainah/k-dance-planner-ai"

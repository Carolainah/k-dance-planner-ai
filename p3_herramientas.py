# SECCIÓN 3 · AGENTE FUNCIONANDO (25 pts) · herramientas de K-Dance Planner AI
import re

from langchain_core.tools import tool

import mesa
from motor import buscar_en_mcp, llamar_api

NIVELES = {"principiante", "intermedio", "avanzado", "multinivel"}


# A) HERRAMIENTA PROPIA: estructura verificable, no una recomendación genérica.
@tool
def disenar_estructura_clase(duracion_min: int, nivel: str, necesidad: str) -> dict:
    """Diseña la estructura de una clase de K-Pop Dance en cinco fases.
    Úsala cuando la docente dé duración, nivel y necesidad del grupo. Devuelve minutos
    por fase que suman exactamente la duración y adaptaciones concretas."""
    # Validación robusta: el modelo puede mandar tipos o rangos incorrectos.
    if isinstance(duracion_min, bool) or not isinstance(duracion_min, int):
        return {"error": "duracion_min inválida: debe ser un entero de minutos"}
    if not 20 <= duracion_min <= 180:
        return {"error": "duracion_min fuera de alcance: usa entre 20 y 180 minutos"}
    if not isinstance(nivel, str) or nivel.strip().lower() not in NIVELES:
        return {"error": "nivel inválido: principiante, intermedio, avanzado o multinivel"}
    if not isinstance(necesidad, str) or not (8 <= len(necesidad.strip()) <= 500):
        return {"error": "necesidad inválida: describe la necesidad en 8 a 500 caracteres"}

    nivel = nivel.strip().lower()
    necesidad = necesidad.strip()
    texto = necesidad.lower()
    # Reparto base de la V1 para 60 min: 9/12/24/9/6 = 15/20/40/15/10 %.
    porcentajes = [15, 20, 40, 15, 10]
    minutos = [round(duracion_min * p / 100) for p in porcentajes]
    minutos[2] += duracion_min - sum(minutos)  # ajuste en aprendizaje coreográfico
    nombres = ["Bienvenida y calentamiento", "Preparación técnica",
               "Aprendizaje coreográfico", "Actividad lúdica", "Vuelta a la calma"]
    actividades = [
        "Activación articular, pulso musical y movilidad progresiva; sin estiramiento forzado en frío.",
        "Aislamientos, pasos base y conteos lentos antes de subir velocidad.",
        "Enseñar por bloques de 8 tiempos, unir transiciones y marcar formaciones seguras.",
        "Reto musical breve para aplicar el bloque sin convertirlo en competencia eliminatoria.",
        "Respiración, movilidad suave y cierre con una observación concreta para la siguiente clase.",
    ]
    adaptaciones = []
    if nivel == "multinivel":
        adaptaciones.append("Versión base para principiantes y variación opcional para avanzadas en el mismo conteo; nadie queda esperando.")
    if nivel == "principiante":
        adaptaciones.append("Reducir velocidad, repetir conteos y evitar giros o cambios de nivel complejos hasta dominar la base.")
    if nivel in {"intermedio", "avanzado"}:
        adaptaciones.append("Agregar precisión de ángulos, niveles y limpieza de transiciones solo tras una pasada segura.")
    if "cardiovascular" in texto or "condición" in texto or "condicion" in texto:
        adaptaciones.append("Bloques cortos de desplazamiento y pulso continuo para elevar frecuencia cardiaca de forma progresiva.")
    if "sin saltos" in texto or "alto impacto" in texto or "rodilla" in texto:
        adaptaciones.append("Sustituir saltos por pasos laterales, rebotes pequeños sin despegar o cambios de peso; cuidar alineación de rodillas.")
    if not adaptaciones:
        adaptaciones.append("Ajustar velocidad y amplitud según la respuesta del grupo; la docente valida antes de usar el plan.")

    return {
        "duracion_total_min": duracion_min,
        "nivel": nivel,
        "necesidad": necesidad,
        "fases": [{"fase": n, "minutos": m, "actividad": a}
                  for n, m, a in zip(nombres, minutos, actividades)],
        "suma_minutos": sum(minutos),
        "adaptaciones": adaptaciones,
        "estado": "borrador_pendiente_de_aprobacion_docente",
    }


# B) SERVICIO EXTERNO 1 · API REST pública de iTunes (sin llave).
@tool
def buscar_cancion_itunes(cancion: str, artista: str) -> dict:
    """Busca metadatos de una canción y artista en la API pública de iTunes.
    Úsala para verificar título, artista, álbum y duración antes de planificar."""
    for valor, nombre in ((cancion, "cancion"), (artista, "artista")):
        if not isinstance(valor, str) or not (1 <= len(valor.strip()) <= 120):
            return {"error": f"{nombre} inválida: texto de 1 a 120 caracteres"}
        if any(x in valor for x in ("../", "://", "\n", "\r")):
            return {"error": f"{nombre} inválida: no debe contener rutas ni URL"}
    r = llamar_api(
        "https://itunes.apple.com/search",
        params={"term": f"{cancion.strip()} {artista.strip()}", "media": "music",
                "entity": "song", "limit": 5},
        timeout=10, intentos=3,
    )
    if not r["ok"]:
        return {"error": f"iTunes no está disponible ahora ({r['error']}). No inventes metadatos."}
    resultados = r["datos"].get("results", []) if isinstance(r["datos"], dict) else []
    if not resultados:
        return {"error": "iTunes no encontró esa canción/artista. No inventes metadatos."}
    # Preferir coincidencia de artista; si no, devolver el primer resultado declarándolo.
    elegido = next((x for x in resultados
                    if artista.strip().lower() in str(x.get("artistName", "")).lower()),
                   resultados[0])
    return {
        "cancion": elegido.get("trackName"),
        "artista": elegido.get("artistName"),
        "album": elegido.get("collectionName"),
        "duracion_ms": elegido.get("trackTimeMillis"),
        "genero": elegido.get("primaryGenreName"),
        "fuente": "iTunes Search API",
    }


# C) SERVICIO EXTERNO 2 · servidor MCP en línea (documentación técnica del sistema).
MCP_SERVIDORES = {"documentacion": {"transport": "streamable_http",
                                    "url": "https://docs.langchain.com/mcp"}}
MCP_HERRAMIENTA = "search_docs_by_lang_chain"


@tool
def buscar_documentacion_agente(consulta: str) -> dict:
    """Busca en la documentación oficial de LangChain/LangGraph mediante MCP en línea.
    Úsala para memoria, interrupt/aprobación humana, herramientas o grafo; no para inventar coreografías."""
    if not isinstance(consulta, str) or not (3 <= len(consulta.strip()) <= 300):
        return {"error": "consulta inválida: texto de 3 a 300 caracteres"}
    r = buscar_en_mcp(MCP_SERVIDORES, MCP_HERRAMIENTA, consulta.strip())
    if not r["ok"]:
        return {"error": f"El servidor MCP no respondió ({r['error']}). No inventes enlaces ni contenido."}
    return {"fuente": MCP_SERVIDORES["documentacion"]["url"], "texto": r["texto"][:1500]}


# D) REGISTRO
HERRAMIENTAS = mesa.HERRAMIENTAS_MESA + [disenar_estructura_clase,
                                         buscar_cancion_itunes,
                                         buscar_documentacion_agente]
TIER = {**mesa.TIER_MESA, "disenar_estructura_clase": 1,
        "buscar_cancion_itunes": 1, "buscar_documentacion_agente": 1}
TIPO = {**{n: "librería" for n in mesa.TIER_MESA},
        "disenar_estructura_clase": "propia",
        "buscar_cancion_itunes": "API",
        "buscar_documentacion_agente": "MCP"}
SERVICIOS = [
    {"nombre": "iTunes Search API", "tipo": "API",
     "url": "https://itunes.apple.com/search",
     "para": "Verificar canción, artista, álbum y duración sin llave."},
    {"nombre": "Documentación LangChain/LangGraph (MCP)", "tipo": "MCP",
     "url": MCP_SERVIDORES["documentacion"]["url"],
     "para": "Consultar documentación técnica de memoria, grafo e interrupt."},
]

ENTRADAS_MALAS = {
    "leer_grupo": [{"grupo_id": ""}, {"grupo_id": None}, {"grupo_id": 12345},
                   {"grupo_id": "G-01; DROP TABLE grupos"}, {"grupo_id": "x" * 500}],
    "disenar_estructura_clase": [
        {"duracion_min": 0, "nivel": "multinivel", "necesidad": "condición cardiovascular"},
        {"duracion_min": 60, "nivel": "experto-inventado", "necesidad": "condición cardiovascular"},
        {"duracion_min": 60, "nivel": "multinivel", "necesidad": ""},
        {"duracion_min": "sesenta", "nivel": "multinivel", "necesidad": "condición cardiovascular"},
    ],
    "buscar_cancion_itunes": [
        {"cancion": "", "artista": "ILLIT"},
        {"cancion": "../../admin", "artista": "ILLIT"},
        {"cancion": "x" * 300, "artista": "ILLIT"},
    ],
    "buscar_documentacion_agente": [{"consulta": ""}, {"consulta": "x" * 1000}],
    "registrar_y_enviar_plan_aprobado": [
        {"grupo_id": "G-01", "resumen": "Plan de prueba suficientemente largo",
         "destinatario": "no-es-un-correo"},
    ],
}

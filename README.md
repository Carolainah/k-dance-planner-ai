# K-Dance Planner AI en código

## Problema
Una docente de K-Pop Dance prepara clases para grupos con edades, niveles y necesidades distintas; en la V1 de Lovable el plan salía en cinco fases, pero las recomendaciones podían ser generales y repetitivas. Recibir edad, nivel, duración, canción, objetivos y necesidades no garantiza usarlos: falta una estructura verificable que adapte tiempos y actividades al grupo y que deje la decisión final en la docente.

## Qué hace el agente
- Diseña la estructura de una clase K-Pop de 20 a 180 minutos en cinco fases cuyos tiempos sumen exactamente la duración, con adaptaciones según nivel y necesidad
- Verifica canción y artista en la API de iTunes y consulta documentación de LangGraph por MCP sin inventar resultados si un servicio falla
- Registra y envía el plan aprobado únicamente al contacto sintético registrado del grupo **(requiere aprobación humana)**

## Qué NO hace
- No planifica de forma especializada ballet, jazz, contemporáneo ni danza árabe: la V1 en código se limita a K-Pop Dance.
- No evalúa técnica por video ni sustituye el criterio, la observación en clase o la responsabilidad de seguridad de la docente.
- No registra ni envía planes sin aprobación humana, ni a destinatarios no registrados.
- No inventa canciones, metadatos, enlaces ni documentación: si iTunes o el MCP no responden, lo declara.
- No usa datos reales de alumnas menores de edad; todos los grupos y contactos del laboratorio son sintéticos.

## Instalación (paso a paso)
1. `python -m venv .venv`
2. Activa el entorno: `source .venv/bin/activate` (macOS/Linux) o `.venv\Scripts\activate` (Windows)
3. `pip install -r requirements.txt`
4. Copia `env_example` a `.env` y pega TU llave de Gemini (el archivo `.env` NO se sube: está en `.gitignore`)
5. **Arranque:** `python src/main.py`

## Servicios externos
| Servicio | Tipo | Para qué |
|---|---|---|
| iTunes Search API | API | Verificar canción, artista, álbum y duración sin llave. |
| Documentación LangChain/LangGraph (MCP) | MCP | Consultar documentación técnica de memoria, grafo e interrupt. |

## Modelo y proveedor
Gemini (`gemini-3.1-flash-lite`), nivel gratuito.

## Estructura
`src/` código (p1 a p5 = una sección de la rúbrica cada uno) · `reporte/` evidencia generada · `.gitignore` · `env_example` · `requirements.txt`

## Seguridad
Ninguna llave está en el código: se leen del `.env`. Los datos son sintéticos.

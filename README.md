<img width="498" height="280" alt="image" src="https://github.com/user-attachments/assets/45065088-33ac-46ab-8d47-5e2f2ed62d9a" />

# K-Dance Planner AI en código

Proyecto 4 · Unidad 4 · Tema 4.4 — Ana Carolina Vallarino · Tutor: Omar Valencia

## Problema
Una docente de K-Pop Dance prepara clases para grupos con edades, niveles y necesidades distintas. La V1 en Lovable generaba cinco fases, pero las recomendaciones podían ser generales. Esta versión en código diseña un borrador verificable, adapta tiempos/actividades, verifica la canción y deja el registro/envío sujeto a aprobación docente.

## Qué hace el agente
- Diseña una clase K-Pop de 20 a 180 minutos en cinco fases que suman exactamente la duración.
- Verifica canción/artista en iTunes Search API y consulta documentación LangChain/LangGraph por MCP.
- Guarda borradores; registrar/enviar requiere aprobación humana y destinatario registrado.

## Qué NO hace
- No planifica de forma especializada ballet ni otros estilos fuera de K-Pop Dance.
- No evalúa técnica por video ni sustituye a la docente.
- No registra/envía sin aprobación ni a destinatarios externos.
- No inventa metadatos si iTunes o MCP fallan.
- No usa datos reales de alumnas; los grupos son sintéticos.

## Instalación paso a paso
1. `python -m venv .venv`
2. Activa el entorno: `source .venv/bin/activate` (macOS/Linux) o `.venv\Scripts\activate` (Windows).
3. `pip install -r requirements.txt`
4. Copia `env_example` a `.env` y pega TU llave de Gemini. El `.env` no se sube: está en `.gitignore`.
5. Arranque: `python main.py`


## Servicios externos
| Servicio | Tipo | Para qué |
|---|---|---|
| iTunes Search API | API | Verificar canción, artista, álbum y duración |
| Documentación LangChain/LangGraph | MCP en línea | Consultar memoria, grafo e interrupt |

## Modelo y proveedor
Gemini (`gemini-3.1-flash-lite` en la plantilla), nivel gratuito. LangSmith opcional/obligatorio para trazas según rúbrica, con llave propia en `.env` o secretos de Colab.

## Estructura
Código en la raíz del repositorio (`p1` a `p5`, `mesa.py` datos sintéticos, `motor.py`, `main.py`), junto con el notebook, el reporte y la evidencia de Colab · `.gitignore` · `env_example` · `requirements.txt`

## Seguridad
Ninguna llave está en el código. Datos sintéticos. Guardrails en `p5_controles.py`: lista blanca, validación de destinatario, límites, redacción y aprobación humana nivel 3.

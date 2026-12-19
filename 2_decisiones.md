| Decisión | Opción elegida | Alternativa | Razón |
|---|---|---|---|
| Framework | LangGraph | LangChain create_agent / solo n8n | Pausa humana, estado persistente y política entre modelo y herramientas. |
| Memoria de corto plazo | Checkpointer SQLite por thread_id | Reenviar historial a mano | Permite reanudar conversación y aprobación. |
| Memoria de largo plazo | Store SQLite por usuario | JSON suelto | Preferencias estables separadas del hilo y sin datos de alumnas. |
| Modelo | Gemini nivel gratuito | Modelo de pago | Costo cero para el curso; por eso solo datos sintéticos. |
| Servicio musical | iTunes Search API sin llave | Inventar metadatos o scraping | Verificación externa simple con timeout y reintentos. |
| MCP | Docs LangChain/LangGraph en línea | Documentación copiada en el prompt | Consulta externa trazable; si cae, el agente lo declara. |
| Acción crítica | Registrar/enviar nivel 3 con interrupt | Enviar automáticamente el borrador | La docente conserva la decisión final. |
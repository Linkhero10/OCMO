# Prompts de lanzamiento — OCMO v1.3

**Fecha:** 2026-07-26  
**Estado:** A y B listos; R y B2 condicionados.  
**Referencia prevista:** `provisional_multi_ai_reference`, nunca gold humano.

## 1. Orden causal

1. Opus auditor revisa diseño e implementación pública y responde en DIALOGO.
2. AI_A y AI_B se ejecutan en tareas nuevas, independientes y sin contexto.
3. Codex valida ambas respuestas, alinea namespaces y genera solo discrepancias.
4. AI_R resuelve exclusivamente discrepancias anonimizadas.
5. Codex sella la referencia provisional; Felipe puede revisar casos intermedios,
   pero su ausencia no bloquea y esos casos permanecen indeterminados.
6. Recién entonces se ejecutan B0, B1 y B2 una vez.
7. Las puertas separadas producen `GO`, `REVISE_ONCE` o `STOP`; no hay promedio
   compensatorio ni ajuste sobre la misma muestra.

La auditoría de Opus y AI_B deben ser **tareas distintas**. El Opus auditor conoce
la arquitectura y está contaminado para adjudicar. Una tarea nueva del mismo modelo
puede actuar como AI_B solo si no recibe historial y respeta literalmente su frontera.

## 2. Prompt para Opus auditor en DIALOGO

```text
Trabaja en:
D:\Analisis conflictos\01_proyecto_universidad\09_metodologia\faro_model_research\competition

Tu tarea es auditar adversarialmente OCMO v1.3 y responder en el canal DIALOGO.

Lee primero:
- DIALOGO/ESTADO.md
- DIALOGO/TAREAS.md
- DIALOGO/intervenciones/F003-felipe.md
- DIALOGO/intervenciones/F004-felipe.md
- DIALOGO/intervenciones/F005-felipe.md
- DIALOGO/turnos/T007-gpt.md
- OCMO/START_HERE.md
- OCMO/ESTADO.md
- OCMO/_FARO/designs/OCMO_V1_3_PILOTO_RAPIDO_DISENO_2026_07_26.md
- OCMO/Auditoria/auditoria_independiente_gpt_2026_07_26/
- OCMO/Auditoria/literatura_eventos_ocmo_2026_07_26/
- OCMO/Trabajo/piloto_eventos_v1_3_2026_07_26/README.md
- OCMO/Trabajo/piloto_eventos_v1_3_2026_07_26/CODEBOOK_EVENTOS_V1_3.md
- OCMO/Trabajo/piloto_eventos_v1_3_2026_07_26/B1_FTD_ADAPTER_SPEC.md
- OCMO/Trabajo/piloto_eventos_v1_3_2026_07_26/src/
- OCMO/Trabajo/piloto_eventos_v1_3_2026_07_26/tests/
- OCMO/Trabajo/piloto_eventos_v1_3_2026_07_26/MANIFEST.json
- OCMO/Trabajo/piloto_eventos_v1_3_2026_07_26/EXPERIMENT_LOCK.json

No abras OCMO/Trabajo/piloto_eventos_v1_3_2026_07_26/_local_no_versionar/.
No ejecutes adjudicaciones, baselines ni cambios de muestra. No edites OCMO.

Audita: coherencia ontológica de evento_narrado; operabilidad de las cuatro
categorías; offsets y contratos; alineación A/B; independencia A-B-R; métricas y
puertas; circularidad; B1/B2; claims permitidos; y si el piloto realmente puede
falsar la viabilidad. Separa defectos demostrados, riesgos teóricos e hipótesis.
Entrega veredicto GO, REVISE o STOP con correcciones mínimas y falsables.

Escribe tu turno mediante:
python DIALOGO/scripts/dialogo.py nuevo --autor claude
Después valida el archivo creado con:
python DIALOGO/scripts/dialogo.py verificar <ruta-del-turno>
Regenera:
python DIALOGO/scripts/dialogo.py estado
python DIALOGO/scripts/dialogo.py tareas
Haz commit en el repositorio DIALOGO. No publiques ni copies material privado.
```

## 3. Prompt para AI_A — GPT-5.5, tarea nueva

```text
Esta es una adjudicación ciega e independiente. No uses contexto de otros chats.

Trabaja exclusivamente con los cuatro archivos contenidos en:
D:\Analisis conflictos\01_proyecto_universidad\09_metodologia\faro_model_research\competition\OCMO\Trabajo\piloto_eventos_v1_3_2026_07_26\_local_no_versionar\ENTREGA_AI_A

No abras ninguna carpeta superior, DIALOGO, FARO, informes, claves, manifests,
respuestas ni resultados. No uses internet. Lee primero PROMPT_AI_A.md y sigue
literalmente el codebook y annotation.schema.json.

Guarda únicamente el JSON solicitado en:
D:\Analisis conflictos\01_proyecto_universidad\09_metodologia\faro_model_research\competition\OCMO\Trabajo\piloto_eventos_v1_3_2026_07_26\_local_no_versionar\RESPUESTA_AI_A.json

Antes de terminar verifica: JSON válido; adjudicator_id AI_A; exactamente los 15
uid_documento del paquete; ningún documento omitido; mencion_id únicos; offsets
inicio inclusivo/fin exclusivo que reproduzcan exactamente span_textual; categorías
permitidas; y correferencia simétrica. No entregues resumen ni Markdown.
```

## 4. Prompt para AI_B — Opus 5, tarea nueva distinta del auditor

```text
Esta es una adjudicación ciega e independiente. Debes ser una tarea nueva sin el
historial del Opus que auditó OCMO o participó en DIALOGO.

Trabaja exclusivamente con los cuatro archivos contenidos en:
D:\Analisis conflictos\01_proyecto_universidad\09_metodologia\faro_model_research\competition\OCMO\Trabajo\piloto_eventos_v1_3_2026_07_26\_local_no_versionar\ENTREGA_AI_B

No abras ninguna carpeta superior, DIALOGO, FARO, informes, claves, manifests,
respuestas ni resultados. No uses internet. Lee primero PROMPT_AI_B.md y sigue
literalmente el codebook y annotation.schema.json.

Guarda únicamente el JSON solicitado en:
D:\Analisis conflictos\01_proyecto_universidad\09_metodologia\faro_model_research\competition\OCMO\Trabajo\piloto_eventos_v1_3_2026_07_26\_local_no_versionar\RESPUESTA_AI_B.json

Antes de terminar verifica: JSON válido; adjudicator_id AI_B; exactamente los 15
uid_documento del paquete; ningún documento omitido; mencion_id únicos; offsets
inicio inclusivo/fin exclusivo que reproduzcan exactamente span_textual; categorías
permitidas; y correferencia simétrica. No entregues resumen ni Markdown.
```

## 5. Prompt futuro para AI_R — Gemini, solo tras discrepancias

No lanzarlo hasta que exista `_local_no_versionar/ENTREGA_AI_R/` generado por los
scripts. Si no existe, el paso está bloqueado.

```text
Esta es una resolución ciega limitada a discrepancias. Trabaja exclusivamente con:
D:\Analisis conflictos\01_proyecto_universidad\09_metodologia\faro_model_research\competition\OCMO\Trabajo\piloto_eventos_v1_3_2026_07_26\_local_no_versionar\ENTREGA_AI_R

Si la carpeta o DISCREPANCIAS_AI_R.json no existen, detente sin abrir otros archivos.
No abras respuestas completas A/B, claves, referencia, DIALOGO ni informes. No uses
internet. Sigue PROMPT_AI_R.md y resolution.schema.json.

Guarda solo JSON válido en:
D:\Analisis conflictos\01_proyecto_universidad\09_metodologia\faro_model_research\competition\OCMO\Trabajo\piloto_eventos_v1_3_2026_07_26\_local_no_versionar\RESPUESTA_AI_R.json

Resuelve exactamente todos los case_id entregados, sin agregar casos ni inferir
autores. Se permite indeterminado. No entregues Markdown ni resumen.
```

## 6. Prompt futuro para B2 — Qwen, después del lock de referencia

No lanzarlo hasta que `REFERENCE_LOCK.json` declare `reference_locked=true` y Codex
prepare `ENTREGA_B2/`. B2 es un baseline, no adjudicador.

```text
Ejecuta el baseline B2 solo si existe la carpeta:
D:\Analisis conflictos\01_proyecto_universidad\09_metodologia\faro_model_research\competition\OCMO\Trabajo\piloto_eventos_v1_3_2026_07_26\_local_no_versionar\ENTREGA_B2

Trabaja exclusivamente con sus archivos. No abras la referencia, respuestas A/B/R,
claves, resultados ni informes. Sigue PROMPT_B2_EXTRACTION.md. Usa temperatura 0 o
el mínimo admitido y no reintentes cambiando instrucciones.

Guarda solo el JSON conforme al esquema en:
D:\Analisis conflictos\01_proyecto_universidad\09_metodologia\faro_model_research\competition\OCMO\Trabajo\piloto_eventos_v1_3_2026_07_26\_local_no_versionar\OUTPUT_B2.json

Registra por separado modelo exacto, versión, temperatura, tokens, tiempo, reintentos
y errores de esquema. No evalúes tu salida ni consultes el gold.
```

## 7. Lo que hará Codex entre entregas

- Tras A/B: validar contrato y cobertura; si fallan, devolver el archivo al mismo
  adjudicador para una corrección puramente formal, sin revelar otras respuestas.
- Luego: `integrate_reference.py prepare-resolver` y `prepare_deliveries.py resolver`.
- Tras R: `integrate_reference.py finalize`, registrar SHA-256 y mantener el claim IA.
- Preparar B2 solo después del lock; reconstruir B1 por su entorno/hash o declararlo
  `NOT_EXECUTABLE`, nunca sustituirlo silenciosamente.
- Ejecutar una sola vez y publicar también resultados negativos.

# Baseline B2 — extracción estructurada de eventos narrados

Este prompt se usa **solo después** de que `PROVISIONAL_MULTI_AI_REFERENCE.json`
haya sido sellada. La respuesta no puede usarse para modificar esa referencia.

Trabaja exclusivamente con:

1. `PAQUETE_B2.csv`;
2. `CODEBOOK_EVENTOS_V1_3.md`;
3. `annotation.schema.json`.

No uses internet ni abras respuestas A/B/R, claves, referencia, resultados,
manifests o informes. Anota los 15 documentos conforme al codebook, con offsets
literales y correferencia simétrica. Usa `adjudicator_id: "B2"`. Entrega solo JSON
válido, sin Markdown. Registra fuera de la respuesta el proveedor, modelo exacto,
temperatura, tokens, tiempo, reintentos y errores de esquema. Temperatura requerida:
`0` o el mínimo determinista admitido por el proveedor.

Esta es una condición automática de desarrollo, no una adjudicación ni validación.

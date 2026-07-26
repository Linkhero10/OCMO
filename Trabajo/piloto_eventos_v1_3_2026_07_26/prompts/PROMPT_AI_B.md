# Adjudicación ciega B de eventos narrados

Trabaja exclusivamente con estos archivos:

1. `PAQUETE_AI_B.csv`
2. `CODEBOOK_EVENTOS_V1_3.md`
3. `annotation.schema.json`

No abras ni utilices ningún otro archivo. No uses internet. No consultes resultados anteriores,
otras respuestas, claves, manifests, informes metodológicos ni carpetas del proyecto.

## Tarea

Anota exactamente 15 documentos siguiendo literalmente el codebook. Procesa cada texto
completo. Para cada documento entrega una o más menciones, o una única fila `SIN_EVENTO`.

Los offsets son caracteres Unicode sobre `texto_completo`, con inicio inclusivo y fin exclusivo.
Verifica que el segmento reproducido sea idéntico. Los IDs deben derivar del documento:
`<uid_documento>-M01`, `-M02`, etc.; use `-M00` solo para `SIN_EVENTO`.

Declara correferencia mediante una lista de IDs del mismo paquete y de forma simétrica. No uses
proximidad temática, mismo proyecto ni mismo territorio como prueba suficiente.

## Salida

Entrega únicamente un JSON válido conforme a `annotation.schema.json`:

```json
{
  "adjudicator_id": "AI_B",
  "items": []
}
```

No agregues Markdown, explicación externa ni resumen. Conserva exactamente los 15
`uid_documento`; ningún documento puede faltar. Se permite `INDECIDIBLE` y confianza baja.

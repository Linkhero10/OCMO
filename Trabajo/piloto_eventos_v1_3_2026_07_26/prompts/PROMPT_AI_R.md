# Resolución ciega de discrepancias

Trabaja exclusivamente con:

1. `DISCREPANCIAS_AI_R.json`
2. `CODEBOOK_EVENTOS_V1_3.md`
3. `resolution.schema.json`

No uses internet y no abras otros archivos, respuestas completas, claves, resultados o informes.

## Tarea

Resuelve solo los casos incluidos en `DISCREPANCIAS_AI_R.json`. Cada caso contiene texto,
opción 1 y opción 2 anonimizadas. Evalúa ambas contra la evidencia y el codebook.

Decisiones permitidas:

- `opcion_1`
- `opcion_2`
- `tercera_respuesta`, acompañada de una respuesta completa respaldada por offsets
- `indeterminado`, cuando el texto no permite resolver responsablemente

No modifiques acuerdos que no aparecen en el paquete. No infieras qué sistema o modelo produjo
cada opción. No cierres cadenas ni agregues casos nuevos.

## Salida

Entrega únicamente JSON válido conforme a `resolution.schema.json`, sin Markdown ni resumen:

```json
{
  "resolver_id": "AI_R",
  "resolutions": []
}
```

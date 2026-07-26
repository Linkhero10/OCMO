# Resolucion ciega contrabalanceada de discrepancias

Trabaja exclusivamente con:

1. `DISCREPANCIAS_AI_R2.json`
2. `CODEBOOK_EVENTOS_V1_3.md`
3. `resolution.schema.json`

No uses internet y no abras otros archivos, respuestas completas, claves,
mapas de opciones, resultados o informes. El orden de las opciones fue
contrabalanceado y no informa su origen.

## Tarea

Resuelve exactamente los 189 casos. Evalua cada propuesta contra el texto y el
codebook. Una opcion `null` significa ausencia de una mencion independiente y
puede ser la decision correcta. No presupongas que una opcion no nula debe
aceptarse ni que mas menciones implican mejor cobertura.

Usa `opcion_1`, `opcion_2`, `tercera_respuesta` o `indeterminado`. Justifica cada
caso con evidencia especifica de ese tramo; no reutilices una plantilla generica.
La confianza debe variar con la evidencia. No modifiques acuerdos ausentes del
paquete ni infieras autores.

## Salida

Entrega unicamente JSON valido conforme a `resolution.schema.json`:

```json
{
  "resolver_id": "AI_R2",
  "resolutions": []
}
```

Conserva exactamente los 189 `case_id`, sin duplicados ni omisiones. No agregues
Markdown ni resumen.

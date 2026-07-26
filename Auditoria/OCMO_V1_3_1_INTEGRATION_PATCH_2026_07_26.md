# Correccion post-adjudicacion del integrador OCMO v1.3.1

**Fecha:** 2026-07-26  
**Alcance:** infraestructura de validacion e integracion; no modifica muestra,
codebook, respuestas A/B, puertas, metricas ni baselines.

## Evidencia observada

- `RESPUESTA_AI_A.json`: SHA-256
  `501f2ade1991cd3824695f348dfcd2cc82b712e1a5f9a51090402bf5361f87d2`;
  30 menciones, 15 documentos.
- `RESPUESTA_AI_B.json`: SHA-256
  `140058a1c23db3757d43efa76c516bcf51c52340ea45ffc14e608114e45003c9`;
  188 menciones, 15 documentos.
- Ambas respuestas cumplen el esquema, cobertura, offsets y vocabulario.
- La alineacion produjo 29 menciones solapadas, 1 exclusiva de A y 159
  exclusivas de B. Las 189 entradas de la union difieren en al menos un campo
  sustantivo; esto no equivale aun a 189 errores ni a desacuerdo semantico total.

## Defectos demostrados y correcciones

1. `validate_document` comprobaba correferencias contra IDs del documento,
   aunque el contrato permite enlaces entre documentos del mismo paquete.
   La comprobacion se movio al namespace completo de la respuesta mediante
   `validate_correferences`.
2. El resolver podia recibir una opcion ausente para una mencion no alineada,
   pero `integrate_reference` fallaba si AI_R seleccionaba esa ausencia. Ahora
   esa decision elimina la mencion de la referencia en vez de intentar
   materializar `None`.

Las respuestas originales permanecen intactas y fuera de Git. El paquete AI_R
se genero despues de las correcciones con 189 casos y SHA-256
`74d8369b2f6f7c7cf9de9477daaaec443944ec63a30cf74598b95d3f99a6f088`.

## Verificacion

- 63 pruebas automatizadas aprobadas.
- Regresion explicita para correferencia entre documentos.
- Regresion explicita para seleccionar ausencia en menciones no alineadas.
- `REFERENCE_LOCK.json` no existe todavia; referencia y baselines siguen sin
  ejecutarse.

## Interpretacion permitida

La diferencia 30 frente a 188 demuestra una divergencia extrema de segmentacion
entre los adjudicadores provisionales. Es una senal diagnostica sobre la
operabilidad del codebook, no una estimacion de precision ni un veredicto GO/STOP
antes de la resolucion y las metricas preespecificadas.

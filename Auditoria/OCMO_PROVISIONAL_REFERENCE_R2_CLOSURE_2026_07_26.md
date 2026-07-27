# Cierre de referencia provisional OCMO R2

**Fecha:** 2026-07-26

## Correccion formal

`RESPUESTA_AI_R2_CORREGIDA.json` tiene SHA-256
`dd65d5996e20088d4a90d3dd10d1208f7290bbaa2237583c0f986c482adcc9af`.
El diff contra la respuesta cruda agrega exclusivamente `correferencia_con` en
las nueve terceras respuestas; no cambia decisiones, textos, offsets,
justificaciones ni confianza. El esquema reforzado pasa sin errores.

## Referencia sellada

- Tipo: `provisional_multi_ai_reference`.
- SHA-256: `3c50d5c52abc70ba9aadf7ce18ccd2e030c55089f07cc82d8f220315249b2cd2`.
- Lock privado SHA-256:
  `e6931916d94770eba5f43cfec3c39b33630b78387a797f6bf82dd281ad650c73`.
- 188 menciones en 15 documentos.
- Tipos: 110 actos contenciosos, 35 discursos/contextos, 32
  estados/consecuencias, 10 eventos del mundo y 1 indecidible.
- Contratos de fila, offsets y correferencia: sin errores.

Las 188 menciones tienen `reference_status=resolved_by_ai_r`: el criterio de
acuerdo exacto A/B no produjo menciones unanimes. Por ello, aunque A y B
construyeron el espacio de alternativas, la referencia final esta mediada
integramente por AI_R2. No debe describirse como consenso IA unanime ni gold.

AI_R2 prefirio despues de restituir el orden 178 opciones originadas en B, 2 en
A y 9 terceras respuestas; una propuesta fue eliminada. La preferencia por B
puede reflejar mayor exhaustividad o sobresegmentacion y no se resuelve con esta
misma muestra.

## Estado experimental

- Referencia: sellada y no modificable para esta corrida.
- Validacion humana: no realizada.
- B0/B1/B2: no ejecutados al momento del lock.
- B1 solo puede ejecutarse si se reconstruye el adaptador por contrato; de lo
  contrario debe declararse `NOT_EXECUTABLE`.
- B2 debe producirse sin acceso a la referencia o adjudicaciones.
- Verificacion: 68 pruebas aprobadas.

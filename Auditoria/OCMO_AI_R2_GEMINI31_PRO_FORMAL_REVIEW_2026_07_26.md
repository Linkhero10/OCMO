# Revision formal de AI_R2 — Gemini 3.1 Pro

**Fecha:** 2026-07-26

## Resultado

La respuesta R2 tiene SHA-256
`607f86cc08542019d8f97a7b88dfccf1f3353f583046caaaffa9dbcad777ed85`
y conserva exactamente 189 `case_id` unicos, sin omisiones ni extras.

R2 no reproduce la degeneracion posicional de R1:

- decisiones visibles: 93 `opcion_1`, 87 `opcion_2`, 9 `tercera_respuesta`;
- en 25 casos con dos opciones presentes: 13/12;
- 189 justificaciones distintas;
- confianza: 184 alta y 5 media;
- tras restituir el contrabalanceo: 178 opciones canonicas B, 2 A y 9 terceras.

La preferencia sustantiva por B sigue siendo diagnostica y debe reportarse, pero
ya no coincide con una posicion visible fija.

## Defecto formal pendiente

Las nueve `tercera_respuesta` omiten `correferencia_con`, campo obligatorio del
contrato de mencion. El esquema de resolucion original aceptaba cualquier objeto
y no institucionalizaba ese requisito. Se reforzo el esquema y se agregaron
pruebas de regresion. La respuesta cruda fue copiada sin cambios como
`RESPUESTA_AI_R2_GEMINI31_PRO_RAW.json` en la capa privada.

La misma instancia adjudicadora debe producir una correccion limitada que agregue
solo `correferencia_con` en esas nueve terceras respuestas. Cualquier otro cambio
invalidara la correccion formal. Hasta entonces no se sella la referencia.

## Estado

- R2 sustantiva: provisionalmente aceptable.
- R2 formal: requiere correccion acotada de nueve campos.
- Referencia: no sellada.
- Baselines: no ejecutados.
- Muestra, A, B, R1 y R2 cruda: preservados.
- Verificacion: 67 pruebas aprobadas.

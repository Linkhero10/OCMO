# Adenda de completitud del esquema B2

**Fecha:** 2026-07-26

Antes de ejecutar B2 se detecto que el contrato superior ya era coherente, pero
su esquema solo exigia decision, evidencia e IDs y no institucionalizaba todos
los campos de mencion prometidos por el prompt.

`baseline_output.schema.json` exige ahora tambien tipo, offsets, span, clase de
acto, correferencia y confianza. No cambia la muestra, el codebook, la referencia
ni las metricas. No existia salida B2 al aplicar esta correccion.

- Esquema final SHA-256:
  `a7985029c18b19b07224e7e073e7bf8d617dcb0197239ff31eb07b580f222e8a`.
- El esquema copiado en `ENTREGA_B2` coincide byte a byte.
- 71 pruebas aprobadas.
- B2 continua sin ejecutar.

Esta adenda sustituye solo el hash de esquema anticipado en la puerta anterior;
el resto de sus conclusiones permanece vigente.

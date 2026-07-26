# Rechazo metodologico de AI_R1 y preparacion de AI_R2

**Fecha:** 2026-07-26

## Resultado de validacion

`RESPUESTA_AI_R.json`, producido por Gemini 3.6 Flash, es formalmente valido:
189 resoluciones unicas, cobertura exacta, esquema correcto y SHA-256
`3fe27e30d694ef7c6971b363a650c1dea0281c11c8f18e72e51c8ee5b8dd9a8c`.

No se acepta como resolucion sustantiva por degeneracion observable:

- eligio una opcion no nula en 189/189 casos;
- eligio `opcion_1` en 188/189 y `opcion_2` solo cuando `opcion_1` era nula;
- en los 29 casos con ambas opciones presentes eligio siempre `opcion_1`;
- asigno confianza `alta` en 189/189;
- uso solo siete justificaciones, todas plantillas repetidas.

Como el paquete R1 colocaba siempre B en `opcion_1`, el resultado reproduce la
union de propuestas y no demuestra una lectura independiente caso a caso. El
archivo se conserva intacto como artefacto historico rechazado. No se genero
`REFERENCE_LOCK.json` y no se ejecutaron baselines.

## Correccion

Se preparo `ENTREGA_AI_R2` con los mismos 189 casos y textos, sin agregar ni
eliminar evidencia. El orden se contrabalanceo deterministicamente dentro de
tres estratos: ambas opciones presentes, opcion 1 ausente y opcion 2 ausente.
El mapa de restitucion queda fuera de la entrega. La nueva hoja tiene SHA-256
`ed136953b06ab1091ad49737b3631c7550a5966b315c8c779badc5803203a8b4`.

El prompt R2 explicita que `null` puede ser correcto, prohibe asumir que mas
menciones equivalen a mejor cobertura y exige justificaciones especificas y
confianza sensible a la evidencia. Esta es una correccion de procedimiento
posterior a observar la degeneracion R1, no una preinscripcion original.

## Estado

- Muestra, codebook, A y B: intactos.
- R1: formalmente valido, metodologicamente rechazado.
- R2: paquete preparado, no ejecutado.
- Referencia provisional: no sellada.
- Baselines: no ejecutados.
- Verificacion: 65 pruebas aprobadas.

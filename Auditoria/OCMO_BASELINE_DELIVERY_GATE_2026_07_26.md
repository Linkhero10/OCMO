# Puerta de entrega de baselines OCMO v1.3.1

**Fecha:** 2026-07-26

## Estado de condiciones

- Referencia provisional R2: sellada antes de producir baselines.
- B0: implementado, aun no puntuado.
- B1: `NOT_EXECUTABLE`. Solo existe la especificacion
  `B1_FTD_ADAPTER_SPEC.md`; no existe adaptador mencion-documento ni
  `OUTPUT_B1.json`. No se sustituira por TF-IDF, otro embedding o FTD documental.
- B2: paquete ciego preparado, no ejecutado.

## Correccion contractual B2

El prompt anterior exigia simultaneamente `annotation.schema.json`, cuyo objeto
superior requiere `adjudicator_id` y rechaza propiedades extra, y
`baseline_output.schema.json`, que requiere `baseline_id`. No era posible
satisfacer ambos objetos superiores a la vez.

La entrega B2 usa ahora un unico contrato superior:
`baseline_output.schema.json`, con `baseline_id: B2`. Los campos de mencion se
mantienen en cada item y no se solicita `adjudicator_id`. La correccion ocurrio
antes de observar cualquier salida B2.

## Paquete privado

`ENTREGA_B2` contiene exclusivamente:

- `PAQUETE_B2.csv`, SHA-256
  `efe226e5725ac27b9b09bd4169fd66e638917ac6c620de4fb28e1c70d65aee53`;
- `PROMPT_B2_EXTRACTION.md`;
- `CODEBOOK_EVENTOS_V1_3.md`;
- `baseline_output.schema.json`, SHA-256
  `a5253237505c767dc38f77d1e225f39ec5333f4c210454cee7901f929233f551`.

No contiene referencia, adjudicaciones, claves, mapa de opciones ni resultados.
La generacion es reproducible y pasan 69 pruebas.

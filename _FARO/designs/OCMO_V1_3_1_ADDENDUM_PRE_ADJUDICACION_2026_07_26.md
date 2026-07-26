# Adenda OCMO v1.3.1 previa a adjudicación

**Estado:** corrección metodológica preadjudicación. La v1.3 original, su
`MANIFEST.json`, `EXPERIMENT_LOCK.json` y `SAMPLE_LOCK.json` se conservan.
La muestra, el codebook y los paquetes A/B no cambian. No se observaron
adjudicaciones, referencia ni resultados de baselines antes de esta revisión.

## Correcciones vinculantes

1. **Umbrales.** Los cortes GO/STOP de v1.3 son metas exploratorias de
   factibilidad. No están calibrados en este corpus y no se afirma transferencia
   numérica desde v1.2, FTD, HEBRA ni la literatura.
2. **Decisión intervalar.** La estimación puntual es descriptiva. Hay GO solo si
   el límite inferior del intervalo alcanza el corte GO; hay STOP solo si el
   límite superior queda bajo el corte STOP. Si el intervalo cruza una frontera,
   el resultado es `INTERMEDIATE`. `NOT_EVALUABLE` se reserva para `n < 10` o
   métrica indefinida.
3. **Alcance de STOP.** Un STOP detiene la construcción de L1-L4 y rechaza esta
   operacionalización. No demuestra que OCMO sea inviable como ontología. Una
   segunda réplica independiente con codebook revisado y muestra nueva puede
   justificar archivar la operacionalización, no una sentencia general sobre el
   enfoque.
4. **Origen de referencia.** B0/B1/B2 deben reportarse por menciones unánimes,
   resueltas e indeterminadas cuando corresponda. La diferencia es diagnóstico
   de dificultad; no demuestra sesgo compartido entre modelos porque los casos
   unánimes pueden ser intrínsecamente más fáciles.
5. **Abstención nativa.** Todo baseline automático declara `assigned` o
   `abstained`; este último exige una causa tipada. Las curvas riesgo-cobertura se
   construyen dentro de OCMO y no heredan umbrales de abstención de FTD.

## Consecuencia experimental

Las entregas ciegas A/B siguen válidas porque no cambian unidad, muestra,
codebook ni contrato de adjudicación. La integración y el scoring quedan sujetos
a esta adenda y a `config/experiment_v1_3_1.json`. La modificación ocurrió tras
sellar la muestra, pero antes de cualquier resultado, y se registra como tal para
evitar una falsa preinscripción perfecta.

## Claims permitidos

- OCMO v1.3.1 es un piloto exploratorio, falsable y todavía no ejecutado.
- La referencia futura será provisional multi-IA, no gold humano.
- Las puertas prueban esta operacionalización sobre esta muestra, no superioridad
  frente a papers ni validez general del modelo.

## Claims prohibidos

- Que los umbrales fueron validados o transferidos.
- Que una diferencia por origen de referencia identifica causalmente sesgo IA.
- Que abstención OCMO equivale a abstención FTD o HEBRA.
- Que un STOP único invalida toda arquitectura centrada en objetos.

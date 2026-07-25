# Nota: retirada de `_arbitraje_mapping_PRIVADO.json`

**Fecha de retirada:** 2026-07-25. **Alcance:** solo la rama actual. **La historia no se
reescribió.**

## Qué era ese archivo

El mapa de desanonimización del arbitraje de los 15 desacuerdos de FTD. Contenía exactamente
una entrada por par —`PAIR-0001`, `PAIR-0004`, … `PAIR-0058`— con la correspondencia entre las
etiquetas anonimizadas mostradas al árbitro (`X`, `Y`) y los dos adjudicadores reales (`v1` =
GPT-5.6 Thinking, `v2` = subagente aislado de Claude). Ocho filas con `v1` como `X` y siete con
`v2` como `X`, tal como declara el informe de cierre en §3.4.2.

**Verificado antes de retirarlo:** el archivo no contenía datos personales, credenciales,
tokens ni ninguna otra información. Solo la correspondencia X/Y → v1/v2 de esos 15 pares.

## Por qué se retira

El archivo fue publicado en un repositorio público en commits anteriores. Es el mapa que el
cegamiento del arbitraje existía para ocultar: quien lo abra sabe, para cada uno de los 15
desacuerdos, cuál de las dos etiquetas en disputa provenía de cada adjudicador.

## Qué NO invalida

**El arbitraje estaba cerrado antes de la publicación del mapa.** El árbitro (S2b) emitió sus
15 veredictos sobre la hoja anonimizada y el resultado se selló antes de que el mapa se
desanonimizara para el análisis. La publicación posterior **no invalida retrospectivamente** el
ejercicio ni ninguna de las cifras derivadas de él (11 `desacuerdo_de_escala`, 3
`material_insuficiente`, 1 `ambiguedad_textual_genuina`, 0 errores de lectura identificados;
reparto 9/6 entre adjudicadores).

Las limitaciones del arbitraje siguen siendo exactamente las que el informe de cierre ya
declaró en §3.4.3 —cegamiento incompleto por exposición accidental a una salida previa— y no
aumentan por esta publicación.

## Qué SÍ impide hacia adelante

**Este mapeo no puede reutilizarse como secreto en futuras réplicas.** Cualquier ejercicio que
vuelva a usar los mismos `review_item_id` con la misma asignación X/Y debe considerarse
**no ciego**, porque la correspondencia es recuperable del historial de este repositorio por
cualquiera. Una réplica válida exige una aleatorización nueva sobre identificadores nuevos.

## Dónde sigue estando

En el historial de git, en los commits anteriores a esta retirada. No se reescribió la historia
por decisión explícita: la trazabilidad del proceso vale más que una supresión que, además,
sería incompleta —GitHub conserva los objetos y cualquier clon previo lo tiene—.

Para recuperarlo con fines de auditoría:

```bash
git show d837dc7:cierre_metodologico_2026_07_23/ftd_segunda_adjudicacion/_arbitraje_mapping_PRIVADO.json
```

## Protección futura

`.gitignore` del repositorio incluye ahora los patrones `*PRIVADO*`, `*answer_key*` y `*KEY*`,
de modo que un archivo con esa convención de nombre no vuelve a añadirse por descuido. La
protección es **preventiva, no retroactiva**: no afecta a lo ya publicado.

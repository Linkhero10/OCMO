# Decisiones congeladas del mini-piloto — codebook v1.2

**Fecha:** 2026-07-25. **Estado:** cerradas. Modificar cualquiera de estas obliga a una versión
nueva del codebook y a **muestra nueva**; no se re-anota esta muestra con reglas cambiadas.

---

## 1. Muestra y esfuerzo

| # | Decisión |
|---|---|
| D1 | **30 documentos**: 10 Dominga, 10 Bocamina, 10 Quintero-Puchuncaví. No se reduce a 20 |
| D2 | Selección determinista por cobertura voraz de **diez ejes de dificultad**, semilla `20260725`. Los diez ejes están presentes en la muestra |
| D3 | Esfuerzo estimado **8–12 horas por anotador**; 246.825 caracteres por paquete, mediana 4.607 por documento |
| D4 | **Bloques de trabajo de 90 minutos como máximo**, con parada obligatoria al cumplirse |
| D5 | **Registro de tiempo por documento** obligatorio, en `REGISTRO_TIEMPOS_X.csv`, con número de bloque y observación |

## 2. Unidades y ontología del instrumento

| # | Decisión |
|---|---|
| D6 | Unidad de **observación** = documento. Unidad candidata de **análisis** = mención de acto. El **acto correferido se construye después** de la anotación |
| D7 | Un documento puede contener **cero, una o muchas** menciones. El caso cero se registra con `-M00` y `clase_de_acto = SIN_ACTO` |
| D8 | Toda mención exige **span textual literal**. Sin cita no hay mención |
| D8b | Toda mención exige además **`span_inicio` y `span_fin`**, offsets de carácter con inicio inclusivo y fin exclusivo sobre `texto_completo`. El emparejamiento húngaro y el solapamiento ≥1 carácter se calculan **sobre offsets**, nunca buscando la cadena |
| D9 | `estatus_realizativo`: **seis** valores cerrados |
| D10 | `clase_de_acto`: **nueve** valores cerrados, incluidos `INDECIDIBLE` y `SIN_ACTO` |
| D11 | Solo `realizado` y `retrospectivo` generan nodos de acto en el piloto |

## 3. Las tres reglas revisadas en esta versión

| # | Decisión |
|---|---|
| **D12** | **`retrospectivo` se define por la relación narrativa**, no por distancia en días: el documento presenta el acto como ocurrido **antes del episodio temporal principal que narra**. Los 60 días dejan de ser frontera ontológica |
| **D13** | `dias_acto_publicacion` es **variable descriptiva derivada**, calculada y nunca anotada. Los 60 días quedan como **bandera analítica** para detectar desacoples entre etiqueta narrativa y distancia temporal |
| **D14** | **Granularidad por cambio sustantivo**: se separan actos cuando cambia sustantivamente la **modalidad**, el **objetivo inmediato**, el **lugar**, el **actor ejecutor** o el **intervalo temporal**. Queda derogada la regla «un acto por día y organización convocante» |
| **D15** | **`ACTO_COMPUESTO`** (columna `acto_compuesto`, provisional): cuando una acción colectiva integra varias modalidades y el texto no permite separarlas inequívocamente. Se anota una mención y se listan las modalidades. Si supera el **15 %** de las menciones de acción colectiva, hay que rediseñar la granularidad en `v2` |
| **D16** | **`anunciado` es mención estructurada** que **no** genera nodo de acto realizado. Lleva `estado_ejecucion` (`ejecutado`/`abandonado`/`desconocido`) y `vinculo_ejecucion`. El vínculo anuncio→ejecución **no es correferencia** |

## 4. Métricas y puertas

| # | Decisión |
|---|---|
| D17 | **Ningún κ único global.** Cuatro componentes medidos por separado: detección, atributos, temporalidad, correferencia |
| D18 | Emparejamiento de menciones por **solapamiento de spans ≥1 carácter** (asignación máxima), con ≥50 % como análisis de sensibilidad |
| D19 | Puertas preinscritas, **no modificadas**: P1 F1 ≥ 0,75 · P2 α ≥ 0,67 · P3 α ≥ 0,67 · P4 fecha ±7 d ≥ 0,80 · P5 F1 retrospectividad ≥ 0,70 · P6 CoNLL F1 ≥ 0,65 |
| D20 | **Tres niveles de resultado**: **A** éxito · **B** zona intermedia que obliga a revisar el instrumento y repetir con muestra nueva · **C** detiene la arquitectura y cuestiona la unidad de acto |
| D20b | **Un nivel C detiene, no sentencia.** No autoriza afirmar que el acto «no es identificable en prensa». El abandono definitivo exige **réplica con codebook revisado y muestra nueva**, salvo invalidación conceptual inequívoca |
| D21 | **G7**: ninguna media global compensa el fracaso de **`realizado`**, **`anunciado`**, **documentos sin nombre de proyecto (E5)** ni **conflictos territoriales difusos (E6)** |
| D22 | Ocho estratos de análisis de errores definidos **antes** de ver datos |
| D22b | **Denominadores explícitos:** `n` de un estrato = menciones **emparejadas**; `n ≥ 10` en G7 = diez menciones emparejadas; con n < 5 se reporta sin métrica; con 5 ≤ n < 10 la métrica es orientativa y no activa ni bloquea G7 |
| D22c | **E5 (6 documentos) puede quedar sin potencia.** Si no alcanza 10 menciones emparejadas, la cláusula de G7 sobre E5 se declara **no evaluable**, nunca «superada», y el requisito se hereda a la etapa 2 |

## 5. Correferencia, pertenencia procesual y transitividad

| # | Decisión |
|---|---|
| D23 | **Correferencia de menciones y pertenencia procesual son relaciones distintas.** La primera se anota (`correferencia_con`); la segunda **no**, y se recoge con una pregunta posterior y propia |
| D23b | **Prohibido derivar pertenencia procesual del cierre transitivo de la correferencia**: sería un artefacto de construcción presentado como hallazgo |
| D24 | La prueba de transitividad es **exploratoria, no confirmatoria**: queda **fuera de las puertas** del mini-piloto y no interviene en la decisión go/no-go |
| D24b | Un contraejemplo claro es **evidencia** contra la transitividad; no encontrar ninguno **NO la demuestra**. Se informa el número de tríos examinados |
| D24c | Seis casos operativos de correferencia resueltos en el codebook §6: fecha compatible, nombres alternativos del actor, anuncio frente a ejecución, decisiones sucesivas del mismo expediente, acciones repetidas, y abstención por evidencia insuficiente |

## 6. Anotadores y cegamiento

| # | Decisión |
|---|---|
| D25 | **Los mismos dos anotadores** en el mini-piloto y en la etapa 2 |
| D26 | El acuerdo del mini-piloto es **diagnóstico** (sin entrenamiento previo); el de la etapa 2 es **post-entrenamiento**. Se declara así, no se trata como contaminación |
| D27 | El segundo anotador está ciego a: hipótesis específicas, resultados de HEBRA y FTD, arquitectura OCMO, respuestas esperadas y anotaciones del otro. **Sí conoce el tema general** |
| D28 | Rutas de salida separadas por anotador; identificadores ciegos distintos; orden de documentos distinto |
| D29 | **La sal y todos los mapas de cegamiento viven exclusivamente en `_local_no_versionar/`.** No se envían a ningún anotador ni se incorporan al repositorio |
| D30 | **Prohibido todo uso de LLM** por los anotadores: producir, revisar, sugerir **y consultar siglas**. Prohibida la búsqueda web y el acceso al documento original |
| D30b | La única fuente de referencia autorizada es **`GLOSARIO_SIGLAS.md`**, congelado. Las siglas ausentes se anotan literalmente y se registran en `nota`: su tasa es un resultado del piloto |
| D30c | **Fase de entrenamiento obligatoria** con 5 documentos fuera de la muestra evaluada, anotados primero por separado y discutidos después. Excluida de toda métrica. Los paquetes evaluados no se entregan sin la confirmación de comprensión firmada por ambos |

## 7. Publicación

| # | Decisión |
|---|---|
| D31 | **El texto de prensa no se versiona.** El repositorio es público y son notas de terceros. Los paquetes completos se regeneran de forma determinista |
| D32 | Los hashes se calculan y verifican **sobre el blob de Git**, nunca sobre la copia de trabajo |
| D33 | `MUESTRA_MINIPILOTO.csv` no contiene identificadores de documento, títulos, fecha exacta ni dominio del medio |

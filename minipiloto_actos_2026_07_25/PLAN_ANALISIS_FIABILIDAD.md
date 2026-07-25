# Plan de análisis de fiabilidad — mini-piloto de actos

**Preinscrito.** Se congela junto con el codebook y **antes** de ver ninguna anotación. Toda
métrica que se reporte después debe estar aquí; cualquier análisis adicional se etiqueta
explícitamente como *exploratorio, no preinscrito*.

**Regla general:** no se reporta ningún κ único global. La medibilidad de la capa de actos tiene
cuatro componentes que pueden fallar por separado, y colapsarlos ocultaría el diagnóstico.

---

## 0. Antes de cualquier métrica

1. Ejecutar las siete validaciones del `ESQUEMA_RESULTADOS.md` §1 sobre ambas hojas.
2. Reportar, por anotador: número de menciones, menciones por documento (media, mediana, rango),
   documentos con cero menciones, distribución de `confianza`.
3. **Descriptivos de las marcas nuevas**, que son resultados del piloto por derecho propio:
   - Tasa de `acto_compuesto = si` sobre las menciones de `accion_colectiva`. **Si supera el
     15 %**, la regla de cambio sustantivo (codebook §3.1) no es aplicable con este material y
     hay que rediseñar la granularidad en `v2`.
   - Distribución de `estado_ejecucion` entre las menciones `anunciado`, y cuántas tienen
     `vinculo_ejecucion` no vacío. Es la primera medición de cuántas promesas públicas tienen
     seguimiento observable en el corpus.
   - Distribución de `dias_acto_publicacion` (derivada, §1 del esquema) **cruzada con
     `estatus_realizativo`**. Interesa especialmente el desacople: menciones etiquetadas
     `realizado` con muchos días de distancia, y `retrospectivo` con pocos. Esos casos validan o
     refutan la decisión de definir la retrospectividad por relación narrativa y no por umbral.
4. **Análisis de fatiga y costo**, desde `REGISTRO_TIEMPOS_X.csv`:
   - Menciones por documento según posición dentro del bloque de 90 minutos. Una caída
     sistemática en el último tercio indica que el bloque sigue siendo largo.
   - Minutos por documento frente a longitud del texto: identifica **casos anormalmente
     costosos**, que se revisan uno por uno en la reconciliación como candidatos a regla nueva.
   - Correlación entre tiempo dedicado y acuerdo con el otro anotador, por documento. Si los
     documentos rápidos concentran el desacuerdo, el problema es de esfuerzo; si lo concentran
     los lentos, es de dificultad genuina. **Son diagnósticos opuestos y hay que distinguirlos.**
3. **Ninguna corrección puede hacerse mirando la hoja del otro anotador.** Las correcciones de
   validación se piden por separado y a ciegas.

---

## 1. Detección de menciones

**El problema:** los anotadores no marcan los mismos spans, así que no hay pares alineados de
antemano. Hay que emparejar primero.

**Regla de emparejamiento, preinscrita:** dos menciones del mismo documento se consideran la
**misma mención** si sus spans **se solapan en al menos un carácter**. El emparejamiento se
resuelve como asignación máxima (Hungarian) sobre la matriz de solapamiento, por documento.

- Solapamiento **≥1 carácter** es el criterio principal.
- Se reporta también con **solapamiento ≥50 % del span más corto** como análisis de
  sensibilidad. Si las dos versiones difieren mucho, el problema es de granularidad de span y se
  informa como tal.

| Métrica | Definición |
|---|---|
| Precisión (A como referencia de B) | emparejadas / total de B |
| Recall | emparejadas / total de A |
| **F1** | media armónica |

**Es simétrico por construcción**, así que no hay «anotador correcto». Se reporta también F1 por
caso (Dominga / Bocamina / Quintero) y por eje de dificultad.

**Se reporta además la distribución del número de menciones por documento en cada anotador.** Si
A produce sistemáticamente el doble que B, el desacuerdo es de **granularidad**, no de
detección, y F1 lo esconde. Se cuantifica con la razón de conteos y un test de Wilcoxon pareado
por documento.

---

## 2. Atributos

Solo sobre menciones **emparejadas** (§1). Sobre las no emparejadas no hay atributo comparable.

| Atributo | Métrica | Nota |
|---|---|---|
| `estatus_realizativo` | **α de Krippendorff** (nominal) + κ de Cohen | Se reporta la matriz de confusión 6×6 completa |
| `clase_de_acto` | **α de Krippendorff** (nominal) + κ | Matriz de confusión **8×8**: la clase tiene nueve valores, pero `SIN_ACTO` solo aparece en filas `-M00`, que no tienen span y por tanto **nunca entran en el emparejamiento** de §1. Si apareciera alguna, es un error de anotación y se reporta aparte |
| `actor_ejecutor` | acuerdo exacto tras normalización mínima (minúsculas, sin tildes, sin puntuación) **y** acuerdo laxo (solapamiento de tokens ≥0,5) | Se reportan ambos: la diferencia mide cuánto del desacuerdo es de redacción |
| `actor_destinatario` | ídem | Incluye acuerdo sobre «vacío» |
| `objeto_institucional` | ídem, más tasa de coincidencia en dejarlo vacío | El acuerdo sobre la **ausencia** es tan informativo como sobre el contenido |
| `objeto_territorial` | ídem, y además acuerdo de **nivel** (sitio / localidad / comuna / región) | El desacuerdo de nivel es distinto del de referente |

**Se prohíbe reportar un α promediado sobre los seis atributos.** Cada uno tiene su valor y su
matriz.

**Análisis obligatorio de la diagonal:** para `estatus` y `clase`, reportar el α **por categoría**
(uno-contra-resto). Una categoría central puede fracasar bajo una media global aceptable, y esa
es precisamente la condición de fracaso G7 de `CRITERIOS_GO_NO_GO.md`.

---

## 3. Temporalidad

Sobre menciones emparejadas con `fecha_acto` no vacía en **ambos** anotadores.

| Métrica | Definición |
|---|---|
| Exactitud a ±3, ±7 y ±30 días | fracción de pares cuyas fechas distan ≤ tolerancia |
| Acuerdo de `precision_temporal` | κ sobre las cuatro categorías |
| **F1 de retrospectividad** | tratando `estatus == retrospectivo` como clase positiva |
| Tasa de fecha ausente | fracción con `precision_temporal = desconocida`, por anotador |

**Comparación de fechas parciales:** una fecha `AAAA-MM` se compara con `AAAA-MM-15`; una `AAAA`
con `AAAA-07-01`. Es una convención y se declara; se reporta también restringido a pares donde
**ambos** tienen precisión `dia`, que es la medida limpia.

**Control obligatorio, y es el que más importa:** fracción de menciones donde `fecha_acto`
coincide exactamente con la fecha de publicación. Si es muy alta en un anotador, probablemente
copió la fecha de publicación en vez de fechar el acto, que es el error anticipado en §5 del
codebook. Se reporta por anotador y **no se corrige**: es un dato sobre la medibilidad.

---

## 4. Correferencia

Sobre el cierre transitivo de `correferencia_con` de cada anotador (`ESQUEMA_RESULTADOS.md` §2),
restringido a las menciones **emparejadas** entre ambos, que son las únicas comparables.

| Métrica | Se reporta |
|---|---|
| **MUC** | P / R / F1 |
| **B³** | P / R / F1 |
| **CEAF** (φ₃ y φ₄) | P / R / F1 |
| **CoNLL F1** | media de MUC, B³ y CEAF-φ₄ — **es la métrica de la puerta** |
| **LEA** | si la implementación está disponible; si no, se declara omitida y por qué |

**Se reporta además, por separado:**
- Correferencia **intradocumento** frente a **interdocumento**. Es previsible que la segunda sea
  mucho peor, y promediarlas ocultaría exactamente el resultado que decide la arquitectura.
- Número de cadenas singleton por anotador. Un anotador que no hizo la pasada 4 produce casi
  solo singletons, y eso se detecta aquí, no en el F1.
- Cuántos actos se formaron por **transitividad** y no por declaración directa.

---

## 5. Prueba ontológica: ¿es transitiva la identidad contenciosa?

**Procedimiento.** Sobre las menciones **reconciliadas** (tras la reunión de acuerdo), construir
el grafo no dirigido donde cada nodo es un acto y hay arista entre dos actos si comparten, según
el criterio de identidad contenciosa, las mismas partes y el mismo bien en disputa.

Buscar tríos `A ~ B`, `B ~ C`, `A ≁ C` donde el `≁` sea una **negación declarada**, no una simple
ausencia de arista.

**Para que un trío cuente como contraejemplo, se exige:**
1. Que los dos anotadores, por separado, hayan afirmado `A ~ B` y `B ~ C`.
2. Que al menos uno haya afirmado **explícitamente** que A y C **no** son el mismo proceso
   contencioso — no basta con que no lo haya anotado.
3. Que el trío sobreviva a la reunión de reconciliación.

Para (2) hace falta una pregunta adicional que **no** está en la hoja de menciones: tras la
anotación, a cada anotador se le presenta la lista de sus pares transitivos implicados y se le
pregunta, uno por uno: *«¿A y C pertenecen al mismo proceso contencioso? sí / no / no puedo
decidirlo con estos textos»*. Esta pregunta se hace **después** de entregar la hoja y sobre sus
propias anotaciones, de modo que no contamina la anotación.

**Interpretación, con su asimetría explícita:**

| Resultado | Qué se puede concluir |
|---|---|
| **Se encuentra ≥1 contraejemplo claro** | **La identidad contenciosa no es transitiva.** Es la rama 2 del dilema: no induce partición, y ninguna representación por particiones —ni siquiera una por vista— es adecuada. **Un solo contraejemplo bien documentado basta** |
| **No se encuentra ninguno** | **No demuestra transitividad.** Con 30 documentos y tres casos, el poder es bajo por construcción. Se reporta como «no se hallaron contraejemplos en esta muestra», nunca como «la identidad contenciosa es transitiva» |

Se reporta el número de tríos examinados, que es la medida honesta de cuánta oportunidad tuvo la
refutación.

---

## 6. Análisis de errores — estratos preinscritos

Todas las métricas de §1–§4 se reportan **también** desagregadas por estos ocho estratos. Se
definen ahora, antes de ver los datos, para que la taxonomía no se construya sobre el patrón
observado, que fue el defecto de la clasificación circular del intento anterior.

| # | Estrato | Definido por |
|---|---|---|
| E1 | Múltiples actos por documento | documentos donde **algún** anotador marcó ≥3 menciones |
| E2 | Retrospectivos | menciones con `estatus = retrospectivo` en algún anotador |
| E3 | Anunciados | `estatus = anunciado` en algún anotador |
| E4 | Sin fecha | `precision_temporal = desconocida` en algún anotador |
| E5 | Sin nombre de proyecto | los 6 documentos marcados `sin_proyecto` en `MUESTRA_MINIPILOTO.csv` |
| E6 | Territorial difuso | los 10 documentos del caso Quintero-Puchuncaví |
| E7 | Estado como actor genérico | menciones cuyo `actor_ejecutor` normalizado sea «estado», «gobierno», «la autoridad» o similar |
| E8 | Referencia institucional ambigua | menciones con `objeto_institucional` no vacío pero sin identificador (sin número de RCA, rol ni expediente) |

**Regla de reporte:** un estrato con menos de 5 menciones emparejadas se reporta con su n y sin
métrica. No se calculan porcentajes sobre 3 casos.

---

## 7. Reunión de reconciliación

Se hace **después** de calcular y sellar todas las métricas de §1–§4. El orden importa: si se
reconcilia primero, las cifras de acuerdo dejan de ser interpretables.

1. Sellar por hash las dos hojas de respuestas y el archivo de métricas.
2. Revisar **todos** los desacuerdos, no una muestra.
3. Registrar para cada uno la **causa** en una lista cerrada definida ahora:
   `regla_ausente_en_codebook` · `regla_ambigua` · `lectura_distinta_del_texto` ·
   `granularidad_de_span` · `omision_por_fatiga` · `material_insuficiente`.
4. Producir `codebook_v2` con los cambios, **sin re-anotar esta muestra**.

**La distribución de causas es el insumo principal para decidir si el codebook es reparable.**
Si domina `regla_ausente_en_codebook`, es reparable. Si domina `lectura_distinta_del_texto`, el
constructo puede no ser intersubjetivo y hay que mirar G5.

# Plan de análisis de fiabilidad — mini-piloto de actos

**Preinscrito.** Se congela junto con el codebook y **antes** de ver ninguna anotación. Toda
métrica que se reporte después debe estar aquí; cualquier análisis adicional se etiqueta
explícitamente como *exploratorio, no preinscrito*.

**Regla general:** no se reporta ningún κ único global. La medibilidad de la capa de actos tiene
cuatro componentes que pueden fallar por separado, y colapsarlos ocultaría el diagnóstico.

---

## 0. Antes de cualquier métrica

1. Ejecutar las diez validaciones del `ESQUEMA_RESULTADOS.md` §1 sobre ambas hojas, incluida
   la de offsets, de la que depende que la métrica de detección exista.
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
5. **Ninguna corrección puede hacerse mirando la hoja del otro anotador.** Las correcciones de
   validación se piden por separado y a ciegas.

---

## 1. Detección de menciones

**El problema:** los anotadores no marcan los mismos spans, así que no hay pares alineados de
antemano. Hay que emparejar primero.

**Regla de emparejamiento, preinscrita.** Se calcula **sobre los offsets**
`[span_inicio, span_fin)`, **nunca buscando la cadena en el texto**: dos anotadores copian
fragmentos distintos del mismo pasaje, y la misma frase puede aparecer varias veces en un
documento.

Dos menciones del mismo documento se consideran la **misma mención** si sus intervalos de
caracteres **se solapan en al menos un carácter**, es decir si

```
max(inicio_A, inicio_B) < min(fin_A, fin_B)
```

El emparejamiento se resuelve como **asignación máxima (algoritmo húngaro)** sobre la matriz de
solapamiento en caracteres, documento por documento, maximizando el total de caracteres
solapados. Una mención puede emparejarse con **una sola** del otro anotador.

- Solapamiento **≥1 carácter** es el criterio principal.
- Se reporta también con **solapamiento ≥50 % del span más corto** como análisis de
  sensibilidad. Si las dos versiones difieren mucho, el problema es de granularidad de span y se
  informa como tal.
- Se reporta la **razón de solapamiento** media (caracteres comunes / caracteres de la unión) de
  los pares emparejados: mide si coinciden en el pasaje pero no en su extensión.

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

## 5. Pertenencia procesual y transitividad — ANÁLISIS EXPLORATORIO, NO CONFIRMATORIO

**Estatus.** Este apartado **no forma parte de las puertas del mini-piloto** y su resultado no
entra en la decisión go/no-go. Se ejecuta como exploración y se reporta etiquetado como tal.
Con 30 documentos y tres casos, el poder es bajo por construcción, y presentarlo como prueba
confirmatoria sería exactamente la sobreafirmación que este proyecto viene corrigiendo.

### 5.1 Dos relaciones distintas que no deben mezclarse

| Relación | Qué afirma | Cómo se recoge |
|---|---|---|
| **Correferencia de menciones** | Dos menciones hablan del **mismo acto** | Campo `correferencia_con`, durante la anotación (§4) |
| **Pertenencia procesual** | Dos **actos distintos** pertenecen al mismo proceso contencioso | Pregunta posterior y separada (§5.2). **Nunca** se deriva de cadenas de correferencia |

**Prohibición.** No se infiere pertenencia procesual del cierre transitivo de la correferencia.
Serían dos cosas de distinto tipo, y el resultado sería un artefacto de construcción presentado
como hallazgo.

### 5.2 Cómo se recoge la pertenencia procesual

**Después** de entregada y sellada la hoja de menciones, a cada anotador se le presenta una lista
de **pares de actos distintos** de su propia anotación, y se le pregunta, par por par:

> *«¿Estos dos actos pertenecen al mismo proceso contencioso —la misma disputa, entre las mismas
> partes, sobre el mismo bien en disputa— aunque sean actos distintos?»*
> `sí` / `no` / `no puedo decidirlo con estos textos`

Los pares se seleccionan **antes** de ver las respuestas, con una regla fija: todos los pares de
actos que compartan al menos un actor o un objeto territorial, hasta un máximo de 60 por
anotador para acotar el costo. La selección se sella por hash.

### 5.3 La pregunta de transitividad

Sobre esas respuestas, buscar tríos con `A~B`, `B~C`, `A≁C`, donde `~` y `≁` sean **respuestas
declaradas** («sí» y «no»), nunca ausencias.

Para que un trío cuente como contraejemplo se exige:
1. que **ambos** anotadores hayan respondido «sí» a `A~B` y a `B~C`;
2. que **al menos uno** haya respondido «no» —no «no puedo decidirlo»— a `A~C`;
3. que el trío sobreviva a la reunión de reconciliación.

### 5.4 Interpretación, con su asimetría explícita

| Resultado | Qué se puede decir |
|---|---|
| **≥1 contraejemplo claro** | Es **evidencia** de que la identidad contenciosa no es transitiva, y por tanto de que no induce una partición. **Un solo caso bien documentado es informativo**, porque refutar requiere menos que confirmar. Aun así, con esta muestra se reporta como hallazgo exploratorio que **motiva** una prueba diseñada al efecto, no como demostración |
| **Ninguno** | **No demuestra transitividad.** Se reporta como «no se hallaron contraejemplos en esta muestra», junto con el número de tríos examinados, que es la medida honesta de cuánta oportunidad tuvo la refutación |

**En ambos casos el resultado se reporta fuera de las puertas** y sin consecuencia sobre la
decisión de continuar o detener el mini-piloto.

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

### 6.b Denominadores — qué se cuenta exactamente

Ambigüedades que hay que cerrar antes de anotar, no después.

| Expresión | Significado exacto |
|---|---|
| **`n` de un estrato** | Número de **menciones emparejadas** (§1) que caen en ese estrato. **No** documentos, **no** menciones totales |
| **`n ≥ 10` en G7** | El estrato tiene al menos 10 menciones **emparejadas**. Por debajo de eso, la cláusula de G7 correspondiente **no se evalúa** y se declara *no evaluable por potencia insuficiente* |
| **Métricas estratificadas** | Se calculan **solo sobre menciones emparejadas**. Las no emparejadas no tienen atributo comparable y entran únicamente en el F1 de detección |
| **Estrato con n < 5** | Se reporta con su n y **sin métrica**. No se calculan porcentajes sobre tres casos |
| **Estrato con 5 ≤ n < 10** | Se reporta la métrica **marcada como orientativa**, y **no** puede activar ni bloquear G7 |

**E5 (documentos sin `llm_project_name`) puede quedar sin potencia, y hay que decirlo ahora.**
El estrato tiene **6 documentos** de los 30. Si cada uno produce 2 o más menciones emparejadas,
supera el umbral de 10 y G7 es evaluable; con menos de 1,7 menciones emparejadas por documento
en promedio, **no lo es**. No se puede saber antes de anotar.

**Consecuencia preinscrita:** si E5 queda por debajo de 10, **no se declara que el estrato pasó**
—eso sería un falso alivio— sino que **la cláusula de G7 sobre E5 no pudo evaluarse**, y esa
insuficiencia de potencia **se hereda como requisito de la etapa 2**, donde el estrato sube a 25
documentos por diseño. Lo mismo aplica a E6, que tiene 10 documentos y por tanto más margen.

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

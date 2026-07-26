# Protocolo de anotación piloto — puerta go/no-go de la capa de actos

**Versión:** 1.0 · **Fecha:** 2026-07-25 · **Estado:** ejecutable, pendiente de congelamiento

**Qué decide este protocolo.** Si la relación documento→acto puede medirse con fiabilidad
suficiente sobre prensa chilena en español. De esa respuesta depende que la arquitectura
centrada en objetos (OCMO) siga adelante o que el proyecto se repliegue al documento como átomo
y declare su estimando como *contención mediáticamente visible*.

**Qué NO decide.** No valida la ontología completa, no compara arquitecturas, no evalúa HEBRA ni
FTD. Es una prueba de **medibilidad**, no de rendimiento.

**Presupuesto total estimado:** 5–7 semanas-persona repartidas entre el investigador y un
segundo anotador, sin cómputo pesado.

---

## Regla de oro del protocolo

> **Ninguna cifra producida en un paso puede usarse para modificar el instrumento del mismo
> paso.** El codebook se congela con hash antes de la anotación definitiva, y las correcciones
> solo pueden aplicarse creando una versión nueva y numerada, con su propio hash y su propia
> muestra.

Esta regla existe porque el intento anterior produjo una clasificación circular —una bandera
autoasignada por el anotador se usó como variable independiente para explicar su propio
juicio— y porque un árbitro quedó expuesto a la salida de un intento previo al escribir en una
ruta no vacía. Ambos fallos se vuelven imposibles aquí por diseño, no por disciplina.

---

# Paso 0 — Reparar y congelar los datos

**Duración: 3–4 días. Producto: `corpus_v1_congelado/`.**

| # | Acción | Verificación |
|---|---|---|
| 0.1 | Copiar el CSV original a `corpus_v0_original.csv` **sin tocarlo** y registrar su SHA-256 | El hash queda en `MANIFEST.json` |
| 0.2 | Reparar la doble codificación (`.encode('latin-1').decode('utf-8')` con captura de excepción) en las columnas de texto | Contar `Ã` antes y después; debe pasar de 349 a 0 en `contenido_completo` sin introducir `U+FFFD` (que hoy es 0 y debe seguir siéndolo) |
| 0.3 | Asignar `doc_uid` estable e irreversible (no reutilizar `id`, que puede colisionar entre los dos `source_run`) | `doc_uid` único en 3.742 filas |
| 0.4 | Marcar los 66 títulos normalizados duplicados con `dup_grupo` | Ningún par de duplicados cae en muestras distintas |
| 0.5 | Descomponer los campos multivaluados **sin destruir el original**: crear `accion_lista` (array) junto a `llm_contentious_action_type` intacto | 36,2 % de las filas producen ≥2 elementos |
| 0.6 | Extraer `anio`, `mes` desde `fecha_iso[0:4]`, marcando los 17 sin fecha | — |
| 0.7 | Registrar en `MANIFEST.json` versión de pandas, script, fecha y hash de salida | Reproducible desde cero |

**[REC]** Todo lo que siga lee de `corpus_v1_congelado/` y **nunca** escribe en él.

---

# Paso 1 — Auditoría de la selección

**Duración: 4–5 días. Producto: tasa de falsos positivos y falsos negativos del filtro.**

## 1.1 Por qué no puede hacerse sobre el CSV de 3.742

`llm_include` y `llm_contentious_action_present` son **constantes** (`True` en las 3.742 filas).
El archivo es posterior a un filtro que eliminó los negativos, de modo que **la tasa de falsos
positivos no es estimable ahí**. La auditoría se hace sobre
`07_auditoria_y_base_candidata_qwen_2026_06_22.xlsx` (3.909 documentos, SHA-256 declarado
`61D2D01D…`), que contiene también los excluidos.

## 1.2 Muestra

**200 documentos**, muestreo estratificado y proporcional:

- **100 incluidos** por el filtro y **100 excluidos**.
- Estratos cruzados: **periodo** (≤2017 / 2018–2021 / 2022–2026), **tipo de medio** (medio
  general / medio especializado en minería-energía / medio de ONG o activista / radio o
  universidad), **sector**.
- Semilla fija y registrada. La lista de `doc_uid` seleccionados se sella con hash **antes** de
  ver ningún texto.

## 1.3 La pregunta, literal

> **P1.** Leyendo solo este texto: ¿describe al menos **un acto contencioso** —una acción
> emprendida por alguien contra alguien, o dirigida a alterar el estado de una disputa
> socioambiental— realizado, anunciado o resuelto?
> `sí` / `no` / `no puedo determinarlo con este texto`

> **P2.** (solo si P1 = sí) ¿Cuántos actos **distintos** describe el texto? `1` / `2` / `3` /
> `4 o más`

> **P3.** (solo si P1 = no) ¿Por qué? `es opinión o análisis sin acto` / `es informativo sobre
> el sector sin disputa` / `es sobre otro tema` / `el texto está vacío o es boilerplate`

**El anotador no ve la etiqueta del filtro.** La hoja no contiene `llm_include`,
`llm_contentious_action_present`, `llm_exclusion_reason` ni ninguna columna `llm_*`.

## 1.4 Qué se mide

- Falsos positivos del filtro: incluidos con P1 = no.
- Falsos negativos del filtro: excluidos con P1 = sí.
- **Sesgo del filtro por tipo**: tasa de error cruzada por escala territorial (bahía, salar,
  localidad) y por repertorio (protesta y denuncia frente a recurso y reclamación). Es la
  hipótesis específica de §1.3 del informe: que el aparato conserva el conflicto
  jurídico-administrativo y descarta el contencioso difuso.
- **Distribución de P2**: es la primera medición directa de cuántos actos hay por documento.

## 1.5 Puerta

| Resultado | Consecuencia |
|---|---|
| FP ≤ 15 % y FN ≤ 20 % | Continuar |
| FP > 15 % | El conteo de eventos del corpus está inflado; **toda serie de intensidad debe recalcularse** tras re-filtrar |
| Diferencia de tasa de error entre repertorio institucional y contencioso > 15 puntos | El corpus tiene sesgo de selección sociológicamente relevante; **es un hallazgo publicable por sí solo** y debe declararse en toda la tesis |

---

# Paso 2 — Esquema de actos (antes de anotar nada)

**Duración: 3–4 días. Producto: `codebook_actos_v1.md` + hash.**

## 2.1 El problema que resuelve

Una frase como

> «La comunidad anunció que presentará un recurso y realizó una protesta frente a la
> municipalidad»

contiene un anuncio, un acto futuro posiblemente no realizado y un acto realizado. Sin
distinguirlos, la anotación reproduce exactamente el problema de las celdas multivaluadas del
corpus actual, que es lo que este protocolo existe para superar.

## 2.2 Tipología de menciones

Cada **mención de acto** recibe un `estatus_realizativo` y una `clase_de_acto`. Son dos ejes
independientes y no deben colapsarse.

### Eje A — `estatus_realizativo`

| Valor | Definición | Prueba operacional |
|---|---|---|
| `realizado` | El acto ocurrió y el texto lo reporta como ocurrido | El verbo está en pasado o presente perfectivo y hay fecha imputable |
| `anunciado` | Se declara la intención de ejecutarlo; aún no ocurre | «anunció que presentará», «advirtió que recurrirá» |
| `retrospectivo` | Ocurrió en el pasado y el texto lo menciona como antecedente, no como noticia | La fecha del acto es anterior en más de 60 días a la de publicación |
| `proyectado_por_tercero` | Un tercero afirma que ocurrirá o debería ocurrir | «el alcalde pidió que se fiscalice» |
| `estado_o_consecuencia` | No es un acto sino un estado resultante | «la planta permanece cerrada», «la bahía sigue contaminada» |
| `discurso_sin_acto` | Opinión, análisis o valoración sin acción imputable | Columna de opinión, editorial |

**Regla dura:** solo `realizado` y `retrospectivo` generan nodos de evento. `anunciado` se
registra como **mención con vínculo pendiente** —se resuelve si más tarde aparece el acto
realizado— y es una fuente de información sobre el proceso que ningún sistema previo usó.

### Eje B — `clase_de_acto`

| Valor | Ejemplos |
|---|---|
| `decision_institucional` | RCA aprobada o rechazada, fallo, sanción, decreto, promulgación |
| `procedimiento_administrativo` | ingreso a evaluación, adenda, prórroga, requerimiento, fiscalización |
| `accion_judicial` | recurso, demanda, reclamación, medida cautelar |
| `accion_colectiva` | protesta, marcha, toma, corte de ruta, huelga |
| `accion_discursiva_formal` | declaración pública, carta, denuncia formal, pronunciamiento |
| `acto_de_mercado_o_corporativo` | venta de activos, cambio de titular, inversión, cierre voluntario |
| `instancia_participativa` | consulta indígena, participación ciudadana, mesa de diálogo |

**Regla dura:** `clase_de_acto` es **cerrada**. Si un anotador no puede clasificar, marca
`otro` y escribe la glosa; si `otro` supera el 10 % en el mini-piloto, la tipología es
insuficiente y se revisa **antes** de congelar.

## 2.3 Campos de la ficha de mención

| Campo | Tipo | Nota |
|---|---|---|
| `doc_uid` | id | — |
| `mencion_id` | id | correlativo dentro del documento |
| `span` | texto | **cita literal** que sostiene la mención; obligatorio, sin cita no hay mención |
| `estatus_realizativo` | eje A | — |
| `clase_de_acto` | eje B | — |
| `fecha_acto` | fecha o `indeterminada` | con `precision` ∈ {día, mes, año} |
| `es_retrospectivo` | booleano | derivado, pero anotado a mano para poder validarlo |
| `agente` | texto | quien ejecuta el acto |
| `destinatario` | texto | contra quién o ante quién |
| `objeto_institucional` | texto o vacío | expediente, RCA, causa, contrato, instrumento nombrado |
| `objeto_territorial` | texto o vacío | sitio en disputa al nivel más fino nombrado |
| `confianza` | alta / media / baja | del anotador, no del modelo |

---

# Paso 3 — Mini-piloto y congelamiento

**Duración: 1 semana. Producto: `codebook_actos_v2.md` congelado con hash.**

1. **20–30 documentos**, elegidos para cubrir los casos difíciles a propósito: al menos 5 de
   opinión, 5 retrospectivos o de aniversario, 5 sin proyecto nombrado, 5 con más de dos actos.
2. **Dos anotadores humanos independientes.** El investigador puede ser uno de los dos; el
   segundo no debe haber leído el informe de tercera generación ni conocer las hipótesis.
3. Anotación por separado, sin comunicación, en **rutas de salida distintas y únicas por
   anotador** (esto elimina el fallo de exposición accidental del intento anterior).
4. Reunión de reconciliación: se revisan **todos** los desacuerdos, se registra la causa de cada
   uno y se corrige el codebook.
5. **Congelamiento:** `codebook_actos_v2.md` recibe su SHA-256 y no se modifica más. Cualquier
   cambio posterior obliga a una v3 con muestra nueva.

**Puerta del mini-piloto:** si `otro` en `clase_de_acto` supera el 10 %, o si los dos anotadores
difieren en el **número de menciones** en más del 40 % de los documentos, la tipología no es
utilizable y hay que rediseñarla antes de gastar el presupuesto grande.

---

# Paso 4 — Anotación definitiva

**Duración: 2–3 semanas. Producto: `gold_actos_v1/` con 100–150 documentos doblemente anotados.**

## 4.1 Muestra

**150 documentos**, estratificados y sellados por hash antes de abrirse:

| Estrato | n | Por qué |
|---|---:|---|
| Dominga | 30 | Un proyecto, múltiples arenas institucionales |
| Bocamina / Coronel | 30 | Un conflicto contencioso amplio con ≥5 expedientes |
| **Quintero-Puchuncaví-Concón** | **30** | **Conflicto territorial difuso, multiempresa, sin proyecto central** |
| Resto del corpus, aleatorio | 40 | Evita que el piloto funcione solo porque los casos elegidos tienen referentes identificables |
| Documentos sin `llm_project_name` | 20 | Es el 20,3 % del corpus y es donde se concentra el sesgo de §1.3 |

**[DT] La inclusión de Quintero-Puchuncaví es una corrección deliberada.** Dominga y Bocamina
tienen referentes institucionales relativamente identificables, y un piloto que use solo esos
dos casos puede tener éxito por la composición de la muestra y no por la calidad del método.
Quintero es el caso donde falta el nombre de proyecto en el 47,2 % de los documentos de bahía y
donde el conflicto no tiene un titular único.

## 4.2 Material

Texto **completo** —no truncado— para todos los documentos, en igualdad de condiciones. El
intento anterior confundió toda comparación entre sistemas al ofrecer 1.000 caracteres en un
instrumento y 6.000 en otro. Se registra `longitud_mostrada` por documento.

## 4.3 Cegamiento por diseño

La hoja de anotación contiene: `mencion_uid` opaco, título, texto completo, fecha de
publicación, medio. **No contiene**: `doc_uid` real, ninguna columna `llm_*`, ninguna asignación
de HEBRA o FTD, ni el estrato. El mapa `mencion_uid → doc_uid` vive en un archivo aparte que no
se abre hasta cerrar la anotación.

## 4.4 Qué puede y qué no puede hacer un LLM aquí

| Puede | No puede |
|---|---|
| Pre-segmentar candidatos a mención para que el humano confirme o descarte | Emitir la anotación de referencia |
| Proponer normalización de nombres de actor para revisión humana | Resolver la correferencia del gold |
| Ser **evaluado** contra el gold humano | Ser el evaluador |

**[DT]** Ningún acuerdo IA–IA cuenta como fiabilidad en este protocolo. La razón no es
purista: el mismo tipo de modelo que extrajo los atributos del corpus sería el que juzgara la
estructura construida sobre esos atributos, y esa circularidad no es corregible con más
modelos.

## 4.5 Métricas y puertas

| Componente | Métrica | Puerta |
|---|---|---:|
| Detección de menciones de acto | precisión / recall / F1 entre anotadores | **F1 ≥ 0,75** |
| Atributos (`estatus_realizativo`, `clase_de_acto`, agente, destinatario) | α de Krippendorff | **α ≥ 0,67** |
| Correferencia entre menciones | B³, CEAF, LEA y **CoNLL F1** | **CoNLL F1 ≥ 0,65** |
| Fecha del acto | exactitud con tolerancia ±3 / ±7 / ±30 días | **≥ 0,80 a ±7 días** |
| Retrospectividad | F1 o κ | **F1 ≥ 0,70** |

**Se reportan las cinco siempre, se cumplan o no.** Un único número no decide la viabilidad de
la arquitectura: cada capa tiene su puerta, y es posible que la detección funcione y la
correferencia no, lo que sería un resultado informativo y no un fracaso global.

---

# Paso 5 — Piloto OCEL

**Duración: 1–2 semanas. Producto: log centrado en objetos para tres casos.**

Solo si el Paso 4 pasa sus puertas.

1. Construir el log con los actos anotados: cada evento vinculado a sus objetos tipados
   (`proyecto`, `expediente`, `territorio`, `díada_contenciosa`, `organización`, `instrumento`).
2. Derivar las **dos vistas**: institucional (agrupando por `objeto_institucional`) y contenciosa
   (agrupando por `díada` + `objeto_territorial` + bien en disputa).
3. **La pregunta central del piloto:** ¿pueden producirse esas dos vistas **sin decisiones ad
   hoc**, es decir, sin reglas escritas específicamente para Dominga, Bocamina o Quintero? Si
   cada caso necesita su propia regla, se ha reinventado el diccionario manual de HEBRA v2 con
   otro nombre.
4. **Medir la desalineación entre vistas** y comprobar la predicción del informe: razón alta de
   identidades institucionales por conflicto contencioso en Bocamina, invertida en Dominga.
5. **Responder la pregunta abierta del dilema (§2.1):** ¿es transitiva la identidad contenciosa?
   Se comprueba directamente sobre el gold: buscar tríos A-B-C donde A~B y B~C por criterio
   contencioso y A≁C. **Si existen, la rama 2 del dilema es la verdadera y ninguna partición
   —ni siquiera una por vista— es adecuada.** Es un resultado publicable con 150 documentos.

---

# Criterios de fracaso preinscritos

Se firman antes de ejecutar el Paso 1 y se cumplen.

| # | Condición | Consecuencia editorial |
|---|---|---|
| **G1** | F1 de detección de menciones < 0,60 | La capa de actos no es medible con prensa en español. Se declara y el proyecto se repliega al documento como átomo, con el estimando redefinido como cobertura |
| **G2** | CoNLL F1 de correferencia < 0,50 | Los actos se detectan pero no se pueden unificar entre documentos. OCMO cae; se conserva la extracción de actos como aporte descriptivo |
| **G3** | Exactitud de `fecha_acto` a ±7 días < 0,60 | Toda la temporalidad fina es inviable. Se abandonan latencia, reactivación y cierre como salidas, sin excepción |
| **G4** | Las dos vistas exigen reglas específicas por caso | El log centrado en objetos no generaliza mejor que el diccionario de HEBRA v2. Se reporta como resultado negativo |
| **G5** | El gold humano tiene α < 0,50 en `clase_de_acto` | El constructo no es intersubjetivo. No se reporta ninguna métrica de sistema a nivel de acto |
| **G6** | Se rompe el cegamiento, o el codebook se modifica después del congelamiento | La corrida se declara **inválida** y se repite con muestra nueva. No se reportan sus números «con una advertencia» |

**Qué NO cuenta como fracaso.** Un F1 bajo en términos absolutos no es fracaso si el techo
humano también es bajo: **se reporta siempre el acuerdo entre los dos anotadores como techo
empírico**, y toda métrica de sistema se reporta además normalizada por ese techo.

---

# Amenazas a la validez de este piloto

1. **El segundo anotador es escaso y caro.** Si solo hay un anotador, no hay fiabilidad y el
   protocolo no puede ejecutarse: es la restricción dura del plan y hay que resolverla antes de
   empezar, no durante.
2. **El investigador conoce las hipótesis.** Mitigación parcial: que anote antes de releer el
   informe, y que el segundo anotador no lo haya leído. No es eliminable.
3. **150 documentos no cubren 3.742.** El gold es parcial por construcción. Sirve para decidir
   medibilidad, **no** para estimar tasas poblacionales — es exactamente el error que cometió el
   estrato `inter_subhilo` del intento anterior, que cubría el 0,4–2 % del universo y del que se
   derivaron tasas.
4. **La fecha del acto es la variable más frágil y la más determinante.** Si no se puede
   extraer, no hay temporalidad; y su dificultad es desconocida hasta el mini-piloto.
5. **El sesgo de cobertura no se resuelve aquí.** Este protocolo mide si los actos son
   extraíbles, no si el corpus observa el proceso. Esa sigue siendo una pregunta abierta que
   requiere denominador externo.

# Diseño experimental y aparato probatorio

## Reconstrucción de procesos socioambientales largos a partir de prensa (Chile, 2000–2026)

Versión: 1.0 — 2026-07-24
Rol del documento: **aparato probatorio agnóstico a la arquitectura**. No define el algoritmo.
Cualquier sistema candidato (RollingBERT, OmegaTemporalVMF, un pipeline LLM, un baseline
trivial) debe poder ser evaluado con este mismo instrumento sin modificarlo.

---

## 0. Principios de diseño e invariantes derivados del intento anterior

Las ocho fallas observadas en el intento anterior no se corrigen con "más cuidado". Se
corrigen convirtiéndolas en **invariantes verificables por un validador automático** que
bloquea la corrida si no se cumplen. Esta sección es normativa: todo lo que sigue en el
documento se subordina a ella.

### I1 — Separación estricta entre pregunta de verificación y pregunta normativa

Ningún ítem entregado a un anotador puede requerir conocimiento del mecanismo interno del
sistema. El anotador **solo** emite juicios sobre el mundo (¿estos dos documentos hablan del
mismo proceso? ¿este documento permite adscribirlo a algo?). Las categorías de error del
sistema —"fragmentación falsa", "sobreagregación", "cierre prematuro"— son **derivadas por
el investigador** cruzando la etiqueta humana con la salida del sistema, nunca emitidas por
el anotador.

Regla operativa: si una etiqueta del codebook no puede ser respondida por un lector culto
con acceso solo al material presentado, la etiqueta está mal diseñada y debe eliminarse.

Validador `V1`: el codebook se pasa por una lista de términos prohibidos en el enunciado de
ítems (`cluster`, `arista`, `grafo`, `tópico`, `embedding`, `fragmentación`, `sobreagregación`,
`el sistema`, `el modelo`, `abstención`, `umbral`). Si aparece alguno en un enunciado dirigido
al anotador, el instrumento no se publica.

### I2 — El universo de muestreo nunca puede ser la salida del sistema

Ningún estrato puede definirse por "pares que el sistema unió". Todo estrato se define por
propiedades **observables sin el sistema** (nombre de proyecto extraído, comuna, ventana
temporal, similitud de embedding —que es un insumo compartido por todos los candidatos, no
una salida—, azar). Los pares unidos por el sistema entran como **un** estrato entre varios,
con probabilidad de inclusión conocida, y toda tasa se reporta con estimador
Horvitz–Thompson y su varianza.

Validador `V2`: el archivo de diseño de muestra debe declarar, por estrato, el tamaño
poblacional \(N_h\), el tamaño muestral \(n_h\) y la probabilidad de inclusión \(\pi_h\).
La suma de \(N_h\) debe igualar el universo declarado. Si la cobertura conjunta del universo
de pares es < 100% (por diseño siempre lo será), debe existir un estrato "resto aleatorio"
con \(\pi_h > 0\) que garantice soporte no nulo sobre todo el universo. Sin estrato de soporte
completo, no se calcula ninguna tasa poblacional.

### I3 — La unidad de análisis de una propiedad es la unidad en que la propiedad existe

La abstención es una propiedad **por documento**. Nunca se pregunta por pares. La identidad
de proceso es una propiedad **por par o por adscripción documento→expediente**. La
temporalidad (inicio, silencio, reactivación, cierre) es una propiedad **por trayectoria**.
Cada métrica declara su unidad y no se transfiere entre unidades sin un puente explícito.

Validador `V3`: cada métrica del plan de análisis declara `unidad ∈ {documento, par,
trayectoria, evento_temporal}`. Cruces de unidad requieren una función de agregación
preinscrita y nombrada.

### I4 — Presupuesto de material idéntico y auditable

Todo documento presentado a un anotador se sirve con **exactamente el mismo presupuesto de
material**, independiente del sistema que se esté evaluando: titular completo, fecha, medio,
y cuerpo truncado a **1.800 caracteres** en el último límite de oración anterior al corte.
Comparar dos sistemas con presupuestos distintos está prohibido y es imposible por
construcción: la hoja se genera desde el corpus canónico, no desde la salida del sistema.

Adicionalmente, el anotador declara obligatoriamente la **base de su decisión** (solo
titular / titular + cuerpo parcial / cuerpo suficiente). Esta variable es de control, no
un descarte: permite estimar si el veredicto depende del material.

Validador `V4`: la hoja se rechaza si (a) algún documento tiene cuerpo vacío o < 200
caracteres sin marca explícita `solo_titular = true`; (b) la desviación estándar de la
longitud servida entre sistemas comparados es > 0; (c) algún par tiene ambos cuerpos vacíos.
Los documentos con cuerpo vacío **no se eliminan del universo**: se enrutan a un instrumento
distinto (ítem "solo titular") y se reportan como estrato propio con su propia tasa.

### I5 — Cegamiento por artefacto, no por disciplina

Los identificadores reales de documento **nunca** aparecen en la hoja del anotador. Se usan
identificadores sustitutos:

```
sid = base32( HMAC-SHA256( clave_secreta_corrida , doc_id ) )[:10]
```

- `clave_secreta_corrida` se genera por corrida, se guarda **fuera del repositorio**
  (fichero local en `~/.faro_keys/<run_id>.key`, con el hash del fichero registrado en el
  repositorio pero no su contenido).
- El mapa `sid → doc_id` se escribe cifrado (age/GPG) y **solo** se desencripta en la fase
  de análisis, después del sellado de resultados de anotación.
- El orden de filas se aleatoriza con semilla derivada de la clave, no del `doc_id`.
- La hoja no contiene ninguna columna proveniente del sistema (ni cluster, ni score, ni
  proyecto inferido, ni confianza).

Validador `V5`: escaneo del artefacto publicado buscando (a) cualquier `doc_id` canónico,
(b) cualquier fecha de scraping o URL, (c) cualquier nombre de columna del sistema. Además,
comprobación de que el repositorio no contiene el mapa en claro (`git grep` sobre patrones
de `sid` y `doc_id` en el mismo fichero).

### I6 — Rutas de escritura únicas por corrida

Toda corrida escribe en `runs/<UTC-ISO>_<run_id8>/…`. Ningún proceso puede escribir dos
veces en la misma ruta; el directorio se crea con `O_EXCL` y la corrida aborta si existe.
Un árbitro ciego recibe **solo** un directorio de entrada creado por copia selectiva
(whitelist de ficheros), nunca el directorio de la corrida evaluada.

Validador `V6`: al abrir la carpeta de arbitraje se verifica que su manifiesto contiene
exclusivamente los ficheros de la whitelist y que ningún fichero tiene mtime anterior a la
creación de la carpeta.

### I7 — El nivel intermedio existe en la escala

El colapso observado (23/46 juicios de "mismo proceso" bajaron a "mismo macroproceso" al
ofrecer 5 niveles) no es ruido: es evidencia de que **una escala de 4 categorías sin nivel
intermedio fabrica acuerdo espurio**. La escala oficial tiene 5 niveles jerárquicos
ordenados más un eje ortogonal de suficiencia de evidencia (§2.3). El acuerdo se reporta
**por frontera** (κ para cada dicotomización acumulada), no solo global.

### I8 — Ninguna variable independiente puede ser auto-asignada por el sujeto que se explica

Si se quiere explicar el desacuerdo, la variable explicativa debe provenir de una fuente
distinta del anotador cuyo desacuerdo se explica: propiedades del material (longitud,
medio, año, densidad de menciones), propiedades del par (distancia temporal, coincidencia
de proyecto extraído), o juicio de un tercero. Las banderas auto-declaradas (`base de la
decisión`, `confianza`) se usan como **desenlace secundario o control**, jamás como
predictor causal del propio error.

Validador `V8`: el plan de análisis declara, por cada modelo explicativo, la procedencia de
cada variable (`material`, `par`, `tercero`, `autoinforme`). Un modelo con predictor
`autoinforme` y desenlace del mismo anotador se rechaza.

### I9 — Ninguna cascada de reglas puede tener categorías inalcanzables

Toda taxonomía de errores se implementa como árbol de decisión **con test de alcanzabilidad**:
se generan casos sintéticos que deberían caer en cada hoja y se comprueba que la hoja se
activa. Si una hoja es inalcanzable, la taxonomía está mal ordenada y no se usa.

Validador `V9`: `test_taxonomia_alcanzable.py` — al menos un caso sintético por hoja, y
además se reporta el número de hojas con frecuencia empírica 0 como resultado explícito
("categoría no observada" ≠ "categoría inexistente").

### I10 — Los acuerdos entre LLM no son acuerdos inter-evaluador

Terminología obligatoria y sin excepciones:

| Término permitido | Significado |
|---|---|
| acuerdo inter-anotador (IAA) | entre dos **personas** |
| consistencia inter-modelo | entre dos configuraciones o corridas de LLM |
| estabilidad intra-modelo | misma corrida, semillas/temperaturas distintas |
| concordancia humano-LLM | entre una persona y un LLM |

Está prohibido reportar cualquiera de las tres últimas bajo el nombre de la primera, y
prohibido llamar "evaluador experto independiente" a un LLM en cualquier contexto.

Validador `V10`: el generador de tablas del paper toma el campo `annotator_type ∈ {human,
llm}` desde el registro de anotación; si una tabla etiquetada `IAA` contiene alguna fila con
`llm`, la compilación falla.

---

## 1. DATASETS: partición, sellado y control de contaminación

### 1.1 Corpus canónico

`N = 3.742` documentos, 2000–2026, con el contrato ya existente (`benchmark_corpus_contract.json`).
Se congela un **snapshot inmutable** con hash:

```
corpus_canonico_v1.parquet    sha256: <registrado en MANIFEST.sha256>
```

Columnas de insumo compartido (disponibles a todos los sistemas y baselines):
texto, titular, fecha, medio, embedding, BERTopic, y las columnas extraídas por LLM
(proyecto 79,7% no nulo, lugar 98,5%, tipo de lugar, actor demandante/demandado y tipo,
tipo de acción contenciosa 100%, geo).

### 1.2 Partición por **caso**, no por documento

Partir aleatoriamente por documento contamina: dos documentos del mismo conflicto en
distintas particiones filtran información. La unidad de partición es el **caso ancla**
(conjunto de documentos vinculables a un expediente/proceso externo identificable) más un
residuo de documentos no asignados a ningún caso.

| Partición | Contenido | Tamaño objetivo | Uso permitido | Aperturas |
|---|---|---|---|---|
| **DEV** | 6–7 casos ancla + 40% del residuo | ~1.500 docs | desarrollo, tuning, iteración del codebook, inspección visual libre | ilimitado |
| **TEST** | 5–6 casos ancla + 40% del residuo | ~1.500 docs | evaluación con protocolo preinscrito | 1 apertura por hipótesis preinscrita, máx. 3 corridas de evaluación por sistema, todas registradas |
| **HOLDOUT** | 3–4 casos ancla + 20% del residuo, sellado | ~750 docs | confirmación final y ÚNICA | **1 sola apertura**, después de sellar el manuscrito de resultados |

Asignación de casos a particiones: sorteo estratificado por (a) duración del conflicto
(<5, 5–10, >10 años), (b) presencia de reactivación tras ≥24 meses de silencio en el
referente externo, (c) volumen de cobertura (terciles), (d) macrozona. Los cinco casos
conocidos (Dominga, Ventanas, Bocamina, Alto Maipo, Estrategia Nacional del Litio) **no
pueden ir todos a DEV**: Dominga y Ventanas → DEV (son los casos de desarrollo del
codebook, ya inspeccionados y por tanto quemados); Alto Maipo y Bocamina → TEST;
Estrategia Nacional del Litio → HOLDOUT (es el caso de macroproceso sin proyecto único,
el más difícil, y debe evaluarse ciego).

### 1.3 Contaminación: qué la produce y cómo se bloquea

| Vía de contaminación | Bloqueo |
|---|---|
| El investigador ya vio TEST al explorar | Se registra un **log de inspección**: cada vez que se abre un documento de TEST/HOLDOUT en cualquier herramienta, se anota `doc_id`, fecha, motivo. Los documentos inspeccionados quedan marcados y se reporta el % de TEST quemado. Si supera el 10%, TEST se degrada a DEV y se promueve un nuevo TEST desde el residuo. |
| Ajuste de hiperparámetros contra TEST | Los hiperparámetros se congelan en un fichero firmado (`params_frozen.json` + hash) antes de la primera corrida en TEST. Cualquier cambio posterior obliga a declarar la corrida como "exploratoria" y no puede reportarse como confirmatoria. |
| El anotador ve la salida del sistema | I5 + I1. Además, el anotador nunca tiene acceso de lectura al repositorio de código ni a la carpeta `runs/`. |
| El mismo anotador anota DEV y luego TEST del mismo caso | Prohibido: el anotador secundario (pagado) trabaja **solo** en TEST y HOLDOUT. El investigador, inevitablemente contaminado, es anotador primario en DEV y anotador **secundario ciego** en TEST solo para ítems de casos que no inspeccionó (verificable en el log). |
| LLM usado en evaluación entrenado/promptado con el gold | El prompt del LLM auxiliar se sella con hash y nunca contiene ejemplos del split que evalúa; los few-shot salen exclusivamente de DEV. |
| Fuga por metadatos | La hoja no contiene medio+fecha exactos cuando eso identifica trivialmente el caso; se sirve `medio` categorizado (nacional/regional/especializado) y `fecha` en mes-año para los ítems de identidad. La fecha exacta solo se sirve en ítems temporales, donde es el objeto del juicio. |

### 1.4 Registro de corridas

`runs/<UTC>_<run_id8>/` con: `params_frozen.json`, `corpus_hash`, `git_commit`, `seed`,
`output/`, `MANIFEST.sha256`, `preregistro_ref`. Ninguna corrida sin `preregistro_ref` puede
entrar en una tabla del paper.

---

## 2. ANOTACIÓN

### 2.1 Quién anota qué

| Rol | Persona | Splits | Instrumentos | Horas |
|---|---|---|---|---|
| A0 — constructor de expedientes ancla | investigador | todos | dossiers externos (§3.1) | 60–80 |
| A1 — anotador primario | anotador pagado / colega (formado) | TEST, HOLDOUT | I-ADSCR, I-PAR, I-SUF | ~70 |
| A2 — anotador secundario | investigador (solo ítems no quemados) o segundo colega | 35% solapamiento de TEST | mismos | ~25 |
| A3 — árbitro | tercera persona (colega, 1 sesión) | solo desacuerdos adjudicados | I-ARB | 8–12 |
| L1 — LLM auxiliar | modelo | DEV para pre-filtro; TEST solo como **sistema comparador**, nunca como referente | ver §4.5 | — |

### 2.2 Unidades e instrumentos

Cuatro instrumentos, cada uno con **una sola** unidad de análisis (I3):

**I-SUF — suficiencia y adscribibilidad (unidad: DOCUMENTO).**
Es la contraparte humana de la abstención. Se aplica antes que todo lo demás.

**I-ADSCR — adscripción documento↔expediente (unidad: PAR documento–expediente).**
El anotador ve el dossier neutro de un expediente (§3.1, redactado desde fuentes externas,
sin lenguaje del sistema) y un documento, y decide el nivel de pertenencia.

**I-PAR — identidad entre dos documentos (unidad: PAR documento–documento).**
Necesario porque no todo el corpus es adscribible a un expediente externo. Es el
instrumento del que se derivan fragmentación y sobreagregación.

**I-TRAY — evaluación de trayectoria (unidad: TRAYECTORIA).**
El anotador ve una **cronología anonimizada** (lista de titulares+fecha, sin marcas de
segmentación) de un conjunto de documentos y marca: primer documento que constituye
inicio del proceso, tramos de silencio ≥18 meses, si tras un silencio hay reactivación
del **mismo** proceso o inicio de otro, y si el proceso está cerrado al final de la serie.
Este instrumento no muestra la segmentación del sistema: el anotador segmenta desde cero.

### 2.3 Codebook: escalas

**Escala E1 — nivel de identidad (ordinal, 5 niveles + ortogonal).**
Se define con una jerarquía explícita de tres pisos, ejemplificada con casos de DEV:

- **macroproceso**: campo de conflicto de largo aliento definido por un objeto de disputa
  compartido y actores estructurales recurrentes (ej.: "descarbonización de la zona de
  Quintero-Puchuncaví-Concón"; "institucionalización del litio en el Salar de Atacama").
- **proceso específico**: disputa identificable con un objeto concreto y una trayectoria
  administrativa/judicial propia (ej.: "cierre de las unidades Ventanas 1 y 2"; "RCA del
  proyecto Dominga y su judicialización").
- **episodio**: secuencia acotada de acciones en semanas o pocos meses dentro de un proceso
  (ej.: "varamiento e intoxicación masiva de agosto de 2018"; "fallo del Tribunal Ambiental
  de Antofagasta de <mes/año>").

Niveles de la escala (aplicable a I-ADSCR y I-PAR):

| Código | Etiqueta | Definición operativa |
|---|---|---|
| 5 | mismo episodio | comparten el mismo hecho fechado o una secuencia continua de días/semanas |
| 4 | mismo proceso específico | mismo objeto de disputa concreto y misma trayectoria administrativa/judicial, aunque en momentos distintos |
| 3 | mismo macroproceso, procesos distintos | comparten el campo de conflicto (territorio + objeto general + actores estructurales) pero los objetos concretos difieren |
| 2 | relacionados, macroprocesos distintos | conexión sustantiva (mismo actor, misma política, precedente invocado) sin campo compartido |
| 1 | no relacionados | ninguna conexión sustantiva |

**Eje ortogonal S — suficiencia de evidencia (no es un nivel de la escala):**

| Código | Etiqueta |
|---|---|
| S0 | el material permite decidir |
| S1 | el material permite decidir solo el piso superior (macro sí/no), no el específico |
| S2 | el material no permite ninguna decisión |

Esta separación es la que resuelve el problema del "indeterminado" que antes competía con
las categorías sustantivas y devoraba la frontera. `indeterminado` deja de ser un nivel.

**Eje de base de decisión B (autoinforme, control, nunca predictor de sí mismo):**
`B ∈ {solo_titular, titular_y_cuerpo_parcial, cuerpo_suficiente}`.

### 2.4 Preguntas literales

**I-SUF (por documento).** Material: titular, mes-año, tipo de medio, cuerpo ≤1.800 car.

> S1. ¿Este texto informa sobre una disputa, controversia, demanda, tramitación o conflicto
> concreto referido a una actividad productiva, energética o extractiva situada en un lugar
> identificable?
> `[sí] [no] [no puedo determinarlo con este material]`
>
> S2. Si respondió sí: ¿el texto permite identificar **de qué** disputa concreta se trata,
> con nombre de proyecto, empresa, instalación o localidad suficientemente específica?
> `[sí, identifica una disputa concreta] [identifica solo un tema general o una política
> nacional] [menciona un conflicto pero no permite identificar cuál] [no aplica]`
>
> S3. ¿Qué elementos del texto sostienen su respuesta? (marque todos)
> `[nombre de proyecto o instalación] [nombre de empresa] [comuna o localidad]
> [organismo o tribunal] [acción concreta fechada: fallo, sanción, protesta, permiso]
> [solo lenguaje general]`
>
> S4. Base de su decisión: `[solo titular] [titular y parte del cuerpo] [cuerpo suficiente]`

Ninguna pregunta menciona sistemas, umbrales o abstención. La "abstención humana" es la
composición `S1=no` ∨ `S2 ∈ {no permite identificar}` — derivada por el investigador.

**I-ADSCR (por par documento–expediente).** Material: dossier del expediente (12–18 líneas,
redactado desde fuentes externas, sin adjetivos evaluativos) + documento con presupuesto I4.

> A1. Según el material, ¿qué relación tiene este texto con el asunto descrito en la ficha?
> `[5 informa el mismo hecho puntual que la ficha describe]`
> `[4 informa el mismo asunto concreto que la ficha, en otro momento]`
> `[3 informa otro asunto, pero del mismo conflicto general (mismo lugar, misma actividad,
> mismos actores de fondo)]`
> `[2 informa un asunto distinto, aunque relacionado (mismo actor, misma política, se cita
> como antecedente)]`
> `[1 no tiene relación sustantiva]`
>
> A2. ¿Qué le permitió decidir? `[coincidencia de nombre de proyecto/instalación]
> [coincidencia de empresa] [coincidencia de lugar] [coincidencia de organismo o causa]
> [continuidad narrativa explícita: "el proyecto rechazado en…"] [solo inferencia por tema]`
>
> A3. Suficiencia: `[S0 pude decidir] [S1 solo pude decidir el conflicto general, no el
> asunto concreto] [S2 no pude decidir nada]`
>
> A4. Base: `[solo titular] [titular y parte del cuerpo] [cuerpo suficiente]`
>
> A5. (opcional, texto libre ≤200 car.) ¿Hay algo en el texto que contradiga la ficha?

**I-PAR (por par documento–documento).** Mismos cinco niveles, enunciado simétrico:

> P1. ¿Qué relación hay entre los asuntos de los que informan estos dos textos?
> (mismos 5 niveles, redactados sin referencia a ficha)
>
> P2. Si respondió 4 o 5: ¿cuál es el asunto concreto? (texto libre ≤120 car., obligatorio).
> Este campo es la **verificación de que el nivel 4/5 no es un artefacto**: si dos anotadores
> dicen "mismo proceso específico" pero nombran asuntos distintos, el juicio se degrada a 3
> en la reconciliación. Es una regla preinscrita, no una decisión post-hoc.
>
> P3. ¿Qué le permitió decidir? (mismas opciones que A2)
>
> P4. Suficiencia `S0/S1/S2` (por par: se pregunta si el par es decidible; la suficiencia
> por documento ya se midió en I-SUF y no se re-pregunta aquí).
>
> P5. Base de decisión para **cada** documento: `doc_izq: […] doc_der: […]`

**I-TRAY (por trayectoria).** Material: 25–60 filas `fecha | titular | tipo de medio`,
orden cronológico, sin ninguna marca del sistema.

> T1. ¿Cuál es la primera fila que, a su juicio, corresponde al inicio del asunto principal
> de esta serie? `[nº de fila] [la serie no tiene un asunto principal identificable]`
>
> T2. ¿Cuántos asuntos concretos distintos alcanza a distinguir en esta serie?
> `[1] [2] [3] [4 o más] [no puedo distinguirlos]`
> T2b. Si ≥2, indique para cada fila a qué asunto pertenece (columna de asignación 1..4, o
> "no sé").
>
> T3. Marque todos los tramos sin cobertura de 18 meses o más que observe. Para cada uno:
> `inicio del silencio [fila] fin [fila]`, y luego:
> `Tras ese silencio, lo que se informa: [continúa el mismo asunto de antes] [es un asunto
> nuevo] [no puedo determinarlo]`
>
> T4. Al final de la serie, ¿el asunto principal parece: `[resuelto o terminado]
> [todavía abierto] [no puedo determinarlo]`? Si respondió "resuelto", ¿qué fila lo indica?
>
> T5. Base: proporción aproximada de filas cuyo titular le resultó informativo
> `[casi todas] [la mitad] [pocas]`

Ninguna pregunta de I-TRAY requiere saber cómo el sistema segmenta. La segmentación humana
se compara **después** con la del sistema.

### 2.5 Cuántas unidades y con qué diseño

Tamaños dimensionados por potencia: para detectar una diferencia de 0,08 en una proporción
cercana a 0,80 con α=0,05 y potencia 0,80 se requieren ~380 unidades por condición; para
comparaciones apareadas de sistemas sobre las mismas unidades, ~250 bastan.

| Instrumento | Piloto (DEV) | TEST | HOLDOUT | Doble anotación | Total unidades |
|---|---|---|---|---|---|
| I-SUF | 60 | 500 | 180 | 35% | 740 |
| I-ADSCR | 40 | 420 | 150 | 35% | 610 |
| I-PAR | 60 | 400 | 140 | 40% | 600 |
| I-TRAY | 4 series | 18 series | 8 series | 50% | 30 series |

**Diseño de muestreo de I-PAR (cumple I2).** Universo: todos los pares
\(\binom{3742}{2} \approx 7{,}0\times10^6\); dentro de TEST, \(\binom{1500}{2}\approx 1{,}12\times10^6\).
Estratos con \(\pi_h\) declarado:

| h | Definición (sin usar salida del sistema) | \(N_h\) aprox. | \(n_h\) |
|---|---|---|---|
| 1 | mismo valor no nulo de `proyecto` extraído | 3–5·10⁴ | 90 |
| 2 | mismo `lugar` + Δt ≤ 24 meses, proyecto distinto o nulo | 1–2·10⁵ | 90 |
| 3 | similitud de embedding en percentil ≥99,5 y no en h1/h2 | 5,6·10³ | 70 |
| 4 | mismo `lugar`, Δt > 60 meses (prueba de reactivación) | 3·10⁴ | 60 |
| 5 | **resto aleatorio simple** (soporte completo del universo) | ~8·10⁵ | 60 |
| 6 | pares que el sistema unió y que no caen en h1–h5 (estrato de auditoría) | variable | 30 |

Toda tasa poblacional se estima con
\(\hat{p}_{HT} = \frac{1}{N}\sum_h \frac{N_h}{n_h}\sum_{i\in s_h} y_i\)
y varianza por estratos; se reportan IC95%. El estrato 6 **no** entra en las tasas
poblacionales: se reporta por separado como "precisión condicional a que el sistema unió",
que es exactamente lo que el intento anterior confundió con una tasa poblacional.

**Muestreo de I-SUF**: muestreo aleatorio estratificado por año (para no sobre-representar
el pico de cobertura), por tipo de medio, y por presencia/ausencia de `proyecto` extraído.
Estrato explícito de documentos con cuerpo corto (<200 car.), servido con el instrumento
"solo titular".

**Muestreo de I-TRAY**: 18 series en TEST = 6 series ancla (documentos vinculados por
referente externo, para medir segmentación contra un esqueleto verificable), 6 series
territoriales (todos los documentos de una comuna en un rango de 10 años, sin filtro por
proceso: mide si el humano y el sistema separan igual), y 6 series **adversariales
sintéticas** (mezcla controlada de dos procesos distintos, o un solo proceso con silencio
inyectado por eliminación de documentos: propiedades conocidas, §3.4).

### 2.6 Costo real

Tiempos medidos en el piloto (asumir hasta que se midan): I-SUF 1,8 min/unidad;
I-ADSCR 2,6 min; I-PAR 3,4 min; I-TRAY 35 min/serie.

| Partida | Cálculo | Horas | Costo CLP |
|---|---|---|---|
| Construcción de expedientes ancla (A0) | 16 casos × 4,5 h | 72 | investigador |
| Piloto y 3 iteraciones de codebook | 2 personas × 6 h + 10 h análisis | 22 | ~120.000 |
| I-SUF | 740 × 1,8 min | 22 | — |
| I-ADSCR | 610 × 2,6 min | 26 | — |
| I-PAR | 600 × 3,4 min | 34 | — |
| I-TRAY | 30 × 35 min | 18 | — |
| Formación del anotador + control de calidad | — | 10 | — |
| Arbitraje (A3) | ~120 desacuerdos × 5 min + formación | 12 | ~150.000 |
| **Subtotal anotación pagada** (≈60% de las horas de instrumentos) | | ~78 | **~780.000** a 10.000 CLP/h |
| Horas del investigador (A0 + A2 + análisis) | | ~140 | — |

Total realista: **~220 horas-persona**, de las cuales ~90 pagadas, **CLP 900.000–1.100.000**.
Si el presupuesto es cero, el recorte defendible es: eliminar HOLDOUT humano (se evalúa solo
con ancla externa y baselines), reducir doble anotación a 25%, y bajar I-PAR a 300 unidades
— con la consecuencia explícita de que los IC de las tasas poblacionales se ensanchan a
±0,07 y las diferencias < 0,10 dejan de ser detectables. Eso se declara en el preregistro,
no se descubre después.

### 2.7 Control de calidad de la anotación

- **Ítems de control (5% de cada hoja)**: pares construidos desde el referente externo con
  respuesta indiscutible (dos notas sobre el mismo fallo judicial → nivel 5; una nota de
  Dominga y una de una huelga portuaria en otro país → nivel 1). Un anotador con < 85% de
  acierto en controles se re-forma y su lote se repite.
- **Ítems repetidos (3%)**: mismo par presentado dos veces con ≥40 ítems de separación →
  estimación de consistencia intra-anotador (test-retest), reportada como tal.
- **Detección de fatiga**: tiempo por ítem registrado; lotes de máximo 60 ítems; se reporta
  la deriva del nivel modal por posición en la hoja.

---

## 3. GOLD STANDARD: qué se construye y qué es autoengaño

### 3.1 Decisión central: **gold parcial anclado en referentes externos verificables**

El referente primario **no** es el juicio humano sobre prensa, y **menos aún** el consenso
entre sistemas o LLMs. Es un **esqueleto de proceso construido desde fuentes documentales
públicas independientes del corpus**:

- **SEA/SEIA**: expedientes de evaluación, RCA, fechas de admisibilidad, adendas,
  calificación, desistimiento, caducidad. Da inicio administrativo, hitos fechados y
  vínculo proyecto↔titular↔ubicación.
- **SMA**: procedimientos sancionatorios, formulación de cargos, programas de cumplimiento,
  resoluciones. Da episodios fechados de conflicto de cumplimiento.
- **Tribunales Ambientales (1º, 2º, 3º)**: causas R/D, reclamaciones, sentencias. Da la
  cadena de judicialización, que es exactamente el hilo de continuidad que un sistema debe
  detectar a través de años de silencio mediático.
- **Diario Oficial / Consejo de Ministros / decretos**: hitos normativos (planes de
  descontaminación, cierre de unidades, Estrategia Nacional del Litio).

Para cada caso ancla se construye un **expediente ancla** con esta estructura:

```yaml
caso_id: ANC-07
nivel: proceso_especifico
macroproceso_id: MAC-02
objeto_disputa: "…"                      # redactado sin lenguaje del sistema
titular_proyecto: "…"
ubicacion: {comuna:…, region:…}
hitos:                                    # solo hitos con fuente documental y fecha
  - {fecha: 2013-09-04, tipo: admisibilidad_EIA, fuente: "SEA e-seia id …"}
  - {fecha: 2017-03-08, tipo: rechazo_comision, fuente: "…"}
  - {fecha: 2021-08-11, tipo: sentencia_TA, fuente: "rol R-…"}
inicio_documentado: 2013-09-04
cierre_documentado: null                  # o fecha + tipo de cierre
silencios_documentales: [{desde: 2017-05, hasta: 2020-02}]
relacion_con: [{caso_id: ANC-09, tipo: mismo_macroproceso}]
fuentes: [urls/rol/ids]
```

Propiedades de este gold, que son las que lo hacen defendible:

1. **Es independiente del corpus**: no se deriva de la prensa ni del sistema. Elimina la
   circularidad del gold por consenso.
2. **Es verificable por un tercero**: cada hito tiene un identificador público.
3. **Es explícitamente parcial**: cubre lo que pasa por la institucionalidad. Los conflictos
   sin expediente (protesta sin proyecto tramitado, disputa política) **no** están en él —
   y esa parcialidad es medible y se reporta (§3.2).
4. **Da tres cosas que la prensa no da**: el inicio administrativo real (anterior a la
   primera nota), el hilo de continuidad durante silencios mediáticos, y un criterio de
   cierre no periodístico.

**Cobertura objetivo**: 16 expedientes ancla (≈10–12 procesos específicos + 4–6
macroprocesos), vinculando por adscripción humana ~600–900 documentos, es decir **16–24%
del corpus**. El gold es parcial y se llama parcial.

### 3.2 Cómo se usa un gold parcial sin mentir

Un gold que cubre 20% del corpus **no** permite calcular métricas de partición global. Lo
que permite, y solo eso:

- **Métricas restringidas al subconjunto anclado** \(D_A\): se calculan sobre \(D_A\) y se
  declara `cobertura = |D_A|/N`. Se reportan como "identidad sobre documentos anclados",
  jamás como "identidad del corpus".
- **Métricas condicionales de contención**: para cada expediente ancla, ¿los documentos
  anclados a él caen en un mismo grupo del sistema? (recall de proceso) ¿ese grupo contiene
  documentos anclados a otro expediente? (precisión de proceso). Esto es medible sin conocer
  la etiqueta verdadera del resto.
- **Sesgo de anclabilidad reportado**: se compara \(D_A\) con \(D \setminus D_A\) en año,
  medio, presencia de `proyecto`, longitud y tipo de acción contenciosa. Si \(D_A\) está
  sistemáticamente sesgado (lo estará: sobre-representa proyectos grandes y judicializados),
  se declara y se acota la generalización.
- **Extrapolación solo vía I-PAR con pesos HT**: las tasas poblacionales (fragmentación,
  sobreagregación) vienen del muestreo probabilístico de pares, no del gold anclado. El gold
  anclado da validez de constructo; el muestreo de pares da validez estadística. **Son dos
  patas distintas y no se sustituyen.**

### 3.3 Evaluación de las alternativas

| Estrategia | Veredicto | Razón |
|---|---|---|
| **Anclaje en referentes externos (SEA/SMA/TA/DO)** | **Defendible. Es el referente primario.** | Independiente del corpus y del sistema; verificable por terceros; da continuidad en silencio mediático y criterio de cierre. Limitación honesta: parcial y sesgado hacia lo institucionalizado. |
| **Gold parcial (subconjunto etiquetado exhaustivamente)** | **Defendible como complemento**, con cobertura declarada y métricas restringidas. | Permite métricas de partición reales en un dominio acotado. Nunca se presenta como global. |
| **Gold por consenso humano (2 anotadores + árbitro)** | **Defendible solo para lo no anclable, y solo con IAA reportado por frontera.** | Es un referente de *acuerdo intersubjetivo*, no de verdad. Si κ en la frontera proceso/macroproceso es < 0,40, el consenso no constituye gold: constituye evidencia de que el constructo no está definido a ese nivel, y eso se reporta como hallazgo. |
| **Gold sintético con procesos inyectados** | **Defendible y obligatorio, pero solo para lo que puede probar**: sensibilidad, no validez externa. | Da poder de detección conocido (§3.4). No prueba que el sistema funcione en el mundo. |
| **Consenso entre sistemas / entre LLMs como gold** | **Autoengaño. Prohibido.** | Mide correlación de sesgos compartidos (todos usan los mismos embeddings y las mismas columnas LLM upstream). Fue exactamente el error del intento anterior. |
| **"Validación" por inspección cualitativa del investigador de las salidas** | **Autoengaño si se reporta como evidencia.** | Legítimo para desarrollo en DEV. Cero valor probatorio en TEST. |
| **Coherencia de tópicos (c_v, NPMI) como evidencia de reconstrucción de procesos** | **Autoengaño de constructo.** | Mide interpretabilidad léxica de un tópico, no identidad de un proceso. Se puede reportar como descriptor, nunca como validación de la tarea. |
| **Evaluación sin gold: estabilidad** | Defendible como **condición necesaria, no suficiente**. | Un sistema inestable no puede ser correcto; un sistema estable puede estar consistentemente equivocado (agrupar todo en uno es perfectamente estable). Siempre acompañada de baselines degenerados. |
| **Evaluación sin gold: consistencia interna** | Defendible, limitada. | Coherencia entre el nivel macro y el específico (los grupos específicos deben anidar en los macro), entre geo y proceso, entre cronología declarada y fechas de documentos. Detecta incoherencias, no aciertos. |
| **Evaluación sin gold: predicción prospectiva** | **Defendible y es la prueba más fuerte disponible sin gold.** | Entrenar/ajustar con corpus truncado en \(t_0\) y predecir propiedades verificables en \(t>t_0\): ¿los procesos declarados abiertos en \(t_0\) reciben cobertura después? ¿los declarados cerrados no? ¿los documentos posteriores se adscriben al proceso que el sistema predijo? El referente es el futuro observado, no un juicio. Ver §6.4 y §9. |

### 3.4 Gold sintético: construcción con propiedades conocidas

No se generan textos artificiales (destruye el registro lingüístico). Se **recombinan
documentos reales del corpus** con transformaciones cuyo efecto verdadero se conoce:

| Manipulación | Propiedad conocida inyectada | Qué debe detectar el sistema |
|---|---|---|
| **Fusión adversarial**: unir los documentos de dos procesos específicos del mismo macroproceso en un solo flujo | verdad: 2 procesos | separarlos (mide sobreagregación con verdad conocida) |
| **Escisión adversarial**: partir un proceso ancla en dos mitades temporales separadas por 0/12/24/48 meses de silencio artificial (eliminando documentos) | verdad: 1 proceso | reunirlas (mide fragmentación en función del silencio: da la **curva de sensibilidad a la reactivación**) |
| **Inyección de silencio calibrado** en 6 duraciones × 10 procesos | duración exacta del silencio | curva de detección de reactivación con umbral de silencio en el eje x |
| **Dilución con distractores**: añadir k documentos de otro territorio con la misma actividad | k conocido | no absorberlos |
| **Degradación de columnas LLM**: enmascarar `proyecto` en 0/25/50/75/100% de los documentos | nivel de degradación | curva de dependencia (§9) |
| **Documentos vacíos/solo titular** inyectados en proporción conocida | irreducibilidad conocida | abstenerse en ellos (verdad de abstención conocida) |

Solo el sintético provee **verdad de abstención con referente objetivo**: un documento cuyo
cuerpo se truncó a titular es, por construcción, un documento sobre el que abstenerse es
correcto si el titular no identifica el asunto. Esto sostiene la curva riesgo-cobertura
sin depender del juicio humano — y el juicio humano (I-SUF) se usa para validar que la
verdad sintética coincide con la percepción humana (concordancia esperada ≥ 0,75).

### 3.5 Reconciliación y construcción del gold de consenso (lo no anclable)

1. Dos anotadores independientes (ciegos entre sí y al sistema).
2. Acuerdo exacto en E1 → etiqueta final.
3. Desacuerdo de 1 nivel adyacente **dentro** del mismo piso jerárquico (4 vs 5, 1 vs 2) →
   se toma el nivel **más conservador** (regla preinscrita, evita inflar identidad).
4. Desacuerdo que cruza la frontera 4/3 (proceso vs macroproceso) o 3/2 → **arbitraje ciego
   obligatorio** por A3, que ve los mismos materiales y la definición jerárquica, pero **no**
   las respuestas previas ni cuál anotador dijo qué.
5. Si A1 y A2 declaran nivel 4/5 pero los textos libres de P2 nombran asuntos distintos →
   degradación automática a 3 (regla §2.4).
6. Si algún anotador declara S2 → el ítem sale del gold y entra en el conjunto
   "no decidible por humanos con este material", que se reporta con su tamaño y se usa como
   **referente de abstención humana**, no como fallo del sistema.

El gold de consenso se sella con hash antes de compararlo con cualquier salida del sistema.

---

## 4. PROTOCOLO, CEGAMIENTO Y PREINSCRIPCIÓN

### 4.1 Preregistro

Documento `PREREGISTRO_v1.md` con hash SHA-256 publicado (OSF o commit firmado con
timestamp de un servicio externo). Contiene, antes de cualquier corrida en TEST:

1. Hipótesis numeradas H1…Hk, cada una con dirección, métrica exacta, unidad, estadístico y
   umbral.
2. Definición congelada de particiones (lista de `doc_id` por split, en fichero hash-eado).
3. Diseño de muestreo con \(N_h, n_h, \pi_h\).
4. Codebook completo con las preguntas literales.
5. Taxonomía de errores (§8) con su test de alcanzabilidad ya pasado.
6. Plan de análisis: estadísticos, corrección por multiplicidad (Holm–Bonferroni sobre la
   familia de hipótesis confirmatorias; el resto se declara exploratorio), manejo de datos
   faltantes, criterios de exclusión de ítems (definidos por propiedades del material, nunca
   por el resultado).
7. Criterios de fracaso (§11).
8. Lista de baselines obligatorios (§5).

Cambios posteriores se registran en un `ADDENDUM` fechado, y toda métrica afectada se marca
como exploratoria en el paper. No hay excepciones.

### 4.2 Orden de apertura (sellado)

```
Fase A  Congelar corpus + particiones           → hash H_A
Fase B  Construir expedientes ancla (sin ver salidas del sistema) → hash H_B
Fase C  Congelar codebook e instrumentos (piloto en DEV)          → hash H_C
Fase D  Congelar hiperparámetros de TODOS los sistemas y baselines→ hash H_D
Fase E  Ejecutar sistemas y baselines sobre TEST; sellar salidas  → hash H_E
Fase F  Generar hojas ciegas desde el CORPUS (no desde H_E)       → hash H_F
Fase G  Anotar. Sellar anotaciones                                → hash H_G
Fase H  Reconciliar y sellar gold de consenso                     → hash H_H
Fase I  PRIMERA UNIÓN: desencriptar sid→doc_id, cruzar H_E con H_H, calcular métricas
Fase J  Ablaciones y robustez (solo sobre DEV/TEST)
Fase K  Redactar resultados. Sellar manuscrito                    → hash H_K
Fase L  ÚNICA apertura de HOLDOUT. Si contradice, se reporta la contradicción; NO se reescribe H_K
```

La propiedad crítica es que **F depende de A, no de E**. El material del anotador se genera
del corpus congelado; es estructuralmente imposible que refleje la salida de un sistema.
La unión de anotaciones y salidas ocurre en I, con ambos lados ya sellados.

### 4.3 Cegamiento por artefacto: checklist ejecutable

`preflight_hoja.py` bloquea la publicación de una hoja si falla cualquiera de:

- [ ] no contiene `doc_id`, URL, ni fecha de scraping (regex + búsqueda literal)
- [ ] todos los `sid` son HMAC válidos con la clave de la corrida
- [ ] mapa `sid→doc_id` presente solo en fichero cifrado; `git ls-files` no lo lista en claro
- [ ] longitud de cuerpo servida idéntica en distribución entre condiciones (test KS, p>0,99
      por construcción: mismo generador)
- [ ] ningún ítem con ambos cuerpos vacíos; ítems de cuerpo corto enrutados al instrumento
      `solo_titular`
- [ ] orden de filas permutado con semilla derivada de la clave secreta
- [ ] ninguna columna proveniente de `runs/`
- [ ] 5% de ítems de control y 3% de repetidos insertados y registrados en fichero cifrado
- [ ] las hojas de A1 y A2 tienen el mismo material y distinto orden
- [ ] `run_id` único; directorio creado con `O_EXCL`
- [ ] los enunciados pasan la lista de términos prohibidos (V1)
- [ ] los ítems de arbitraje no contienen las respuestas de A1/A2 ni su identidad

### 4.4 Cegamiento entre agentes/personas

- El anotador recibe **solo** un fichero (CSV/XLSX o formulario web) y el codebook. Sin
  acceso al repositorio, sin acceso a `runs/`, sin acceso al listado de casos ancla.
- El árbitro recibe una carpeta creada por whitelist, con `sid` **re-cifrados con una
  segunda clave** (para que no pueda cruzar con la hoja de A1 si la viera).
- Si se usan agentes LLM en el pipeline de análisis, cada uno recibe un directorio de
  trabajo propio y **no** el prompt ni la salida de los demás; los directorios son
  `runs/<run_id>/agents/<agent_name>/` con creación exclusiva.

### 4.5 Qué hace un LLM y qué NO puede hacer nunca

**Puede:**
- Extraer campos estructurados upstream (ya hecho): es parte del sistema evaluado, no del
  evaluador. Su error se propaga y se mide (§9, §10).
- Pre-filtrar candidatos para el muestreo (siempre que el estrato tenga \(\pi_h\) conocido y
  exista el estrato de soporte aleatorio; el pre-filtro cambia la eficiencia, no el sesgo).
- Actuar como **sistema comparador** (baseline LLM: "dado este dossier y este documento,
  ¿pertenece?"), evaluado con el mismo instrumento que todo lo demás.
- Redactar borradores de dossiers ancla **a partir de documentos externos ya recuperados por
  el investigador**, que verifica cada hito contra la fuente y firma el expediente. El LLM
  no aporta hechos: reformatea hechos verificados.
- Verificar mecánicamente el cumplimiento de invariantes (correr los validadores, revisar
  que un codebook no use términos prohibidos).
- Anotar el 100% de la muestra en paralelo a los humanos, para reportar **concordancia
  humano-LLM** como hallazgo metodológico sobre viabilidad de escalar anotación.

**No puede, nunca:**
- Constituir el gold standard, ni por consenso de varios LLMs, ni como "árbitro".
- Reemplazar al segundo anotador humano para calcular IAA.
- Ser llamado "evaluador experto independiente", ni "revisor", ni "juez" en el texto.
- Emitir etiquetas que luego se usen como verdad para evaluar un sistema que consume las
  mismas anotaciones LLM upstream (circularidad: el mismo modelo que produjo `proyecto`
  no puede validar agrupamientos basados en `proyecto`).
- Decidir la exclusión de un ítem o de un caso.
- Ver la salida del sistema evaluado y emitir un juicio de identidad sobre los mismos ítems.
- Elegir entre resultados alternativos, umbrales o especificaciones después de ver métricas.

Regla de reporte: toda tabla que contenga juicios de LLM lleva la columna `annotator_type`
visible, y el pie de tabla dice literalmente "juicios producidos por modelo de lenguaje; no
constituyen acuerdo inter-anotador".

---

## 5. BENCHMARK: baselines obligatorios

Todos corren sobre el mismo corpus canónico, mismo orden, mismos insumos, mismas particiones,
mismas métricas, mismo presupuesto de material humano. Ninguno se ajusta contra TEST.

### 5.1 Baselines triviales (obligatorios; son la vara real)

| Id | Baseline | Por qué existe |
|---|---|---|
| B1 | **Nombre de proyecto exacto**: un proceso por valor distinto de `proyecto`; documentos sin proyecto → abstención | Es la hipótesis nula sustantiva. Si el sistema no lo supera, la contribución es nula. |
| B2 | **Nombre de proyecto normalizado + fuzzy** (misma idea con normalización de variantes) | Controla si la "ganancia" del sistema es solo normalización de cadenas. |
| B3 | **Territorio + ventana temporal**: (comuna, ventana deslizante de 24 meses) | Baseline geo-temporal ingenuo; muy fuerte en conflictos localizados. |
| B4 | **Territorio + tipo de actividad** (sin tiempo) | Aísla el aporte del tiempo. |
| B5 | **Un solo proceso por caso conocido** (oráculo de casos: se le regalan los 5 casos conocidos, resto = 1 grupo) | Mide cuánto del desempeño viene de que los casos conocidos son fáciles. |
| B6 | **Actor demandado (empresa) + territorio** | Baseline por actor. |
| B7 | **Encadenamiento léxico**: unir documentos que comparten ≥2 entidades nombradas y Δt ≤ 12 meses, componentes conexas | Baseline de grafo sin semántica densa. |

### 5.2 Baselines degenerados (obligatorios; detectan métricas rotas)

| Id | Baseline | Función diagnóstica |
|---|---|---|
| D1 | **Todo en un solo proceso** | Cualquier métrica que premie esto está rota. Fija el techo de recall y el piso de precisión. |
| D2 | **Un proceso por documento** (singletons) | Fija el techo de precisión y el piso de recall. |
| D3 | **Partición aleatoria con el mismo número de grupos y la misma distribución de tamaños que el sistema** | Es el **control crítico**: separa "el sistema acierta" de "cualquier partición con esa forma acierta". Se corre 100 veces → distribución nula empírica de cada métrica. |
| D4 | **Etiquetas del sistema permutadas dentro de estratos temporales** | Nulo que preserva la estructura temporal. |
| D5 | **Abstención aleatoria** con la misma tasa que el sistema | Nulo para la curva riesgo-cobertura (equivale a la línea recta de AURC aleatoria). |

### 5.3 Baselines competitivos

BERTopic K20 y natural; RollingLDA (`ttta`); OmegaRollingLDA v4; RollingBERT;
OmegaTemporalVMF; **LLM directo** (adscripción documento↔dossier vía prompt, con presupuesto
de contexto declarado y coste reportado en USD y en tokens).

### 5.4 Cómo se reporta un empate con un baseline trivial

Se define **antes**: superioridad requiere que el límite inferior del IC95% bootstrap de la
diferencia apareada (por documento anclado / por par, con bootstrap por caso ancla para
respetar el agrupamiento) sea **> 0,03** en la métrica primaria (§6.1). Si no:

- El resultado se reporta en el **abstract y en la conclusión** con la frase explícita
  "el baseline X no es superado", no enterrado en un apéndice.
- La tabla principal ordena los sistemas por métrica primaria **sin excluir baselines**, y
  el baseline empatado aparece en la misma fila de rango.
- Se publica un **análisis de por qué**: qué fracción del corpus es trivialmente agrupable
  por nombre de proyecto (esperable: alto, dado el 79,7% de cobertura de `proyecto`), y en
  qué subpoblación (documentos sin proyecto, macroprocesos sin proyecto único, reactivaciones
  a > 48 meses) el sistema **sí** aporta. Un aporte restringido a una subpoblación bien
  definida es una contribución legítima; un aporte inexistente es un resultado negativo y se
  titula como tal.
- El paper cambia de claim: de "sistema que reconstruye procesos" a "estudio que establece
  que la reconstrucción de procesos en prensa chilena es, en su mayor parte, un problema de
  normalización de nombres de proyecto, y que el residuo difícil es X% del corpus con estas
  propiedades". Eso es publicable.

---

## 6. MÉTRICAS

### 6.0 El problema del ARI y por qué se retira como métrica primaria

ARI compara dos particiones **planas** de la misma granularidad. Aquí falla por cuatro
razones simultáneas:

1. **Discrepancia de escala**: si el gold tiene 12 procesos y el sistema 180 grupos, ARI se
   hunde aunque cada grupo del sistema esté correctamente contenido en un proceso del gold
   (fragmentación pura, sin un solo error de mezcla). ARI no distingue "sobre-particionado
   pero puro" de "mezclado".
2. **Degeneración**: con una sola clase en un lado, ARI = 0 por construcción — el valor no
   informa nada, y D1 (todo en un grupo) obtiene 0 igual que un sistema que hace mezclas
   aleatorias.
3. **Jerarquía**: el objeto tiene tres niveles (macroproceso / proceso / episodio). Un
   sistema que confunde dos procesos del mismo macroproceso comete un error **menos grave**
   que uno que mezcla macroprocesos. ARI trata ambos igual.
4. **Gold parcial**: ARI necesita etiquetas para todos los elementos. Con 20% anclado, o se
   restringe (y entonces se calcula sobre \(D_A\), donde sigue teniendo los problemas 1–3) o
   se inventan etiquetas.

ARI y NMI se reportan **solo** en un apéndice, junto a sus valores para D1–D3, como
ilustración de su degeneración. No sostienen ninguna conclusión.

### 6.1 Identidad: métricas que reemplazan a ARI

**Primaria: B³ jerárquico (hB³) con crédito parcial por nivel.**

B³ es por-documento (no por-par ni por-cluster), tolera gold parcial (se calcula sobre los
documentos con etiqueta) y descompone limpiamente en precisión y recall, que es exactamente
la descomposición sobreagregación/fragmentación que se necesita.

Definición. Sea \(C(d)\) el grupo del sistema y \(G(d)\) el proceso del gold. B³ plano:

\[
P_{B^3}=\frac{1}{|D_A|}\sum_{d\in D_A}\frac{|C(d)\cap G(d)|}{|C(d)\cap D_A|},\qquad
R_{B^3}=\frac{1}{|D_A|}\sum_{d\in D_A}\frac{|C(d)\cap G(d)|}{|G(d)|}
\]

Versión jerárquica con crédito parcial. Se define una función de acuerdo entre dos
documentos según el nivel jerárquico compartido:

\[
w(d,d') = \begin{cases}
1{,}0 & \text{mismo proceso específico (y episodio compatible)}\\
0{,}5 & \text{mismo macroproceso, procesos distintos}\\
0{,}15 & \text{relacionados, macroprocesos distintos}\\
0 & \text{no relacionados}
\end{cases}
\]

y se sustituye \(|C(d)\cap G(d)|\) por \(\sum_{d'\in C(d)} w(d,d')\). Los pesos
\((1{,}0;0{,}5;0{,}15;0)\) se **preinscriben** y se acompañan de un análisis de sensibilidad
con \((1;0{,}3;0;0)\) y \((1;0{,}7;0{,}3;0)\): si el ranking de sistemas cambia con los
pesos, el ranking no es robusto y así se reporta.

\(hB^3\text{-}F_1 = 2PR/(P+R)\) es la **métrica primaria**.

**Secundarias obligatorias:**

| Métrica | Qué añade | Referencia conceptual |
|---|---|---|
| **CEAF-e** (alineamiento óptimo 1-a-1 entre grupos y procesos, Kuhn–Munkres) | penaliza explícitamente el desajuste de número de grupos; complementa B³ que puede ser optimista con clusters grandes | coreference resolution |
| **LEA** (link-based entity aware, ponderado por importancia del proceso) | evita que procesos con 3 documentos pesen lo mismo que procesos con 200 | coreference |
| **MUC** | sensible a errores de enlace; se reporta por completitud y porque es el más severo con la fragmentación | coreference |
| **Pureza / pureza inversa** | interpretación directa y comunicable | clustering |
| **Precisión y recall jerárquicos por ancestros (hP, hR, hF)**: se aumenta cada etiqueta con sus ancestros (`episodio ⊂ proceso ⊂ macroproceso`) y se calcula P/R sobre los conjuntos aumentados | mide directamente si el sistema acierta el piso correcto | jerarquías de clasificación |
| **Curva multirresolución**: barrer el parámetro de granularidad del sistema (corte del dendrograma, umbral de enlace, K) y graficar \(hB^3\text{-}P\) vs \(hB^3\text{-}R\) | resuelve el problema de escala de raíz: no se compara un número, se compara una **curva**; el área bajo la curva P–R de partición (AUPRC-part) es el resumen escalar | curva de operación |
| **Comparación contra D3** (partición aleatoria de igual forma) | todas las métricas anteriores se reportan también como **z-score contra la nula empírica de D3** | control crítico |

Regla: ninguna métrica de identidad se reporta sin (a) su IC95% bootstrap agrupado por caso
ancla, (b) su valor para D1, D2 y D3, (c) la cobertura \(|D_A|/N\).

### 6.2 Fragmentación y sobreagregación (tasas poblacionales)

Se derivan **del muestreo de pares con pesos HT**, no del gold anclado, y **no** son
emitidas por el anotador (I1):

- **Tasa de fragmentación** \(=\hat{P}_{HT}(\text{el sistema separó} \mid \text{humano dice
  nivel} \ge 4)\). Es un falso negativo de enlace, estimado poblacionalmente.
- **Tasa de sobreagregación** \(=\hat{P}_{HT}(\text{el sistema unió} \mid \text{humano dice
  nivel} \le 2)\).
- **Error de nivel** \(=\hat{P}_{HT}(\text{sistema unió en el mismo proceso específico}
  \mid \text{humano dice nivel} = 3)\) — el error de granularidad, que es el que el
  codebook de 4 categorías ocultaba.
- **Precisión condicional de enlace** \(=P(\text{humano} \ge 4 \mid \text{sistema unió})\),
  calculada **solo** en el estrato 6 y etiquetada explícitamente como condicional, nunca
  como tasa poblacional.
- Descomposición por estrato con \(N_h\) visible, para que el lector vea de dónde viene el
  peso.

Además, indicadores estructurales sin gold: distribución de tamaños de grupo vs
distribución de duraciones en el gold ancla; número de grupos que solapan un mismo
expediente ancla (fragmentación observada directa); número de expedientes ancla distintos
por grupo (sobreagregación observada directa).

### 6.3 Calidad temporal

Unidad: trayectoria. Referente: hitos del expediente ancla (§3.1) y segmentación humana
(I-TRAY).

| Métrica | Definición |
|---|---|
| **Error de inicio** | días entre el inicio declarado por el sistema y (a) `inicio_documentado` del ancla, (b) la fila marcada en T1. Se reporta mediana, MAD y % dentro de ±90 días. Nota: se espera sesgo positivo estructural (la prensa llega después del expediente); ese sesgo es un **hallazgo sobre el medio**, no un error del sistema, y se reporta desagregado. |
| **Error de cierre** | igual, contra `cierre_documentado`. Solo evaluable en procesos con cierre documentado. |
| **IoU temporal de tramos de actividad** | \(\frac{|I_{sys}\cap I_{gold}|}{|I_{sys}\cup I_{gold}|}\) sobre intervalos activos mensualizados |
| **WindowDiff y \(P_k\)** | métricas estándar de segmentación lineal, aplicadas a la secuencia mensual de un macroproceso segmentado en procesos/estados. Penalizan cerca-de-correcto menos que el conteo exacto de fronteras. |
| **Concordancia de conteo de asuntos** | \(|k_{sys}-k_{humano}|\) desde T2, y su distribución |
| **Coherencia interna temporal** | % de grupos cuya cronología declarada no contradice las fechas de sus documentos (debe ser 100%; < 100% es un bug, no una métrica) |

### 6.4 Detección de reactivación

Se trata como **detección de eventos con tolerancia**, no como clasificación de documentos.

- Definición de evento verdadero: en el gold ancla, un tramo sin cobertura ≥ 18 meses (o
  ≥24, reportado en ambas) seguido de reanudación de actividad del **mismo** proceso; o el
  evento inyectado en el sintético (donde la verdad es exacta).
- Emparejamiento: un evento detectado cuenta como acierto si cae dentro de ±τ del verdadero,
  con τ ∈ {90, 180, 365} días, reportando las tres.
- Métricas: precisión, recall, F1 por τ; **distribución del desfase** (lead/lag) con mediana
  e IQR; y **curva de sensibilidad al silencio**: F1 en función de la duración del silencio
  (0, 12, 24, 36, 48, 60 meses) usando el sintético. Esta curva es el resultado central del
  apartado: dice hasta cuántos años de silencio el sistema mantiene identidad.
- Falsos positivos de reactivación se desagregan en: (i) reactivación declarada donde el
  humano dice "asunto nuevo" (T3), (ii) donde no hubo silencio real.
- Baseline obligatorio: "reactivación = cualquier reanudación de cobertura sobre el mismo
  `proyecto` tras ≥18 meses". Es trivial y probablemente muy fuerte.

### 6.5 Calidad de la abstención (selective prediction)

**No se reporta una tasa de abstención suelta.** La abstención es un mecanismo de predicción
selectiva y se evalúa con su aparato propio.

Sea \(g(d)\in[0,1]\) la confianza del sistema y \(\hat{y}(d)\) su adscripción. Para un umbral
\(\theta\): cobertura \(c(\theta)=P(g\ge\theta)\), riesgo selectivo
\(r(\theta)=E[\ell(\hat y,y)\mid g\ge\theta]\), con \(\ell\) = error de adscripción contra el
referente (gold ancla, gold de consenso, o verdad sintética; se reporta con los tres,
separadamente).

Métricas:

1. **Curva riesgo–cobertura completa** (no un punto), con banda bootstrap.
2. **AURC** (área bajo la curva) y **E-AURC** = AURC − AURC del ordenador óptimo, que
   elimina la dependencia del riesgo base y permite comparar sistemas con exactitud distinta.
3. **Riesgo selectivo a coberturas fijas**: 90%, 75%, 50%. Preinscrito.
4. **Cobertura a riesgo fijo**: mayor cobertura con riesgo ≤ 0,10 y ≤ 0,20.
5. **Comparación con D5** (abstención aleatoria a la misma tasa): si la curva del sistema no
   está por debajo de la de D5 con IC95% disjunto en al menos dos puntos de cobertura, la
   abstención **no ordena nada** y debe reportarse como no funcional.
6. **Concordancia con la irreducibilidad humana**: entre los documentos donde I-SUF dice
   "no permite identificar de qué disputa se trata", ¿qué fracción abstiene el sistema?
   (recall de abstención humana) Y entre los que abstiene, ¿qué fracción el humano sí pudo
   adscribir? (abstención excesiva). Ambas por documento (I3).
7. **Calibración**: ECE y diagrama de fiabilidad de \(g\) contra el acierto observado.
8. **Análisis del "no aplica"**: los documentos donde ambos —humano y sistema— abstienen se
   reportan como una **categoría propia con su tamaño**, no como un dato faltante.

---

## 7. ABLATION STUDIES

Cada ablación se corre sobre DEV para desarrollo y sobre TEST una sola vez, con predicción
teórica registrada **antes** en el preregistro. Una ablación cuya predicción falla es
información: significa que el componente no hace lo que la teoría dice.

| # | Componente apagado | Sustituto | Predicción teórica | Qué falsa |
|---|---|---|---|---|
| A1 | Semántica densa (embeddings) | solo TF-IDF/entidades | ↓ hB³-R notable en documentos sin `proyecto`; ↓ leve donde hay proyecto | que la semántica densa aporta algo más que normalización de nombres |
| A2 | Columnas LLM `proyecto` | enmascarado total | ↓ hB³-F grande; si el ↓ es pequeño, el sistema no dependía de ellas; si es enorme, el sistema **es** B1 con adornos | dependencia upstream (§10) |
| A3 | Columna `lugar`/geo | enmascarada | ↓ moderado, concentrado en conflictos localizados; ↑ sobreagregación entre territorios con la misma actividad | que el territorio individualiza procesos |
| A4 | Actores (demandante/demandado) | enmascarados | ↓ pequeño en identidad, ↓ mayor en separación de procesos del mismo macroproceso | que los actores son lo que distingue procesos dentro de un macroproceso |
| A5 | Componente temporal (tratar el corpus como atemporal) | sin tiempo | ↑ sobreagregación entre procesos consecutivos en el mismo lugar; colapso de la detección de reactivación a ~0 | que el tiempo hace trabajo real y no es decorativo |
| A6 | Memoria de largo plazo / ventana limitada a 24 meses | ventana corta | ↑ fragmentación con Δt grande; caída de F1 de reactivación concentrada en silencios > 24 meses | que la memoria explícita es lo que sostiene la identidad tras silencio |
| A7 | Jerarquía (partición plana) | un solo nivel | error de nivel (§6.2) sube; hB³ con pesos jerárquicos cae más que B³ plano | que la jerarquía captura estructura real y no es solo presentación |
| A8 | Mecanismo de abstención | forzar adscripción de todo | AURC deja de existir; hB³-P cae en documentos irreducibles; el error total sube en la cola | que abstenerse mejora la calidad de lo afirmado |
| A9 | Regla de cierre | nunca cerrar | error de cierre indefinido; ↑ falsos positivos de continuidad; el sistema pierde poder predictivo prospectivo (§9) | que declarar cierre añade información verificable |
| A10 | Enlace de grafo / propagación transitiva | solo similitud par a par por umbral | ↑ fragmentación fuerte, ↓ sobreagregación | que la transitividad ayuda más de lo que daña |
| A11 | Anclas / semisupervisión (si existe) | sin anclas | si el ↓ es grande, hay riesgo de circularidad: las anclas pueden estar inyectando el gold | circularidad (crítico para OmegaTemporalVMF) |
| A12 | Todo salvo el mecanismo mínimo | = B1 | debe ser peor que el sistema completo por > 0,03 en hB³-F, o el sistema no aporta | la existencia de contribución |

Ablaciones factoriales: A2×A3×A5 en diseño 2³ completo (8 corridas × 5 semillas) para
estimar interacciones, que es donde suelen esconderse las contribuciones falsas.

---

## 8. ANÁLISIS DE ERRORES

### 8.1 Taxonomía preinscrita (definida antes de ver resultados)

Se define como un **árbol de decisión sobre variables observables**, no sobre juicios
retrospectivos. Entradas: etiqueta humana reconciliada (nivel E1, eje S), salida del sistema
(mismo grupo / distinto grupo / abstención), y propiedades del material y del par
(disponibles sin el sistema).

```
E0  Sin error: sistema y humano concuerdan al nivel de proceso específico.

RAMA 1 — el humano pudo decidir (S0) y el sistema NO abstuvo:
  E1  Fragmentación                  humano ≥4, sistema separó
      E1a  fragmentación temporal     Δt > 24 meses
      E1b  fragmentación por medio    los dos docs de medios de distinto tipo, Δt ≤ 24m
      E1c  fragmentación por vocabulario  Δt ≤ 24m, mismo tipo de medio, similitud emb. < p50
      E1d  fragmentación por dato faltante  `proyecto` nulo en ≥1 doc
      E1e  fragmentación residual     ninguna de las anteriores
  E2  Sobreagregación                humano ≤2, sistema unió
      E2a  sobreagregación territorial   mismo `lugar`, actividad distinta
      E2b  sobreagregación por actor     mismo actor demandado, objeto distinto
      E2c  sobreagregación léxica        similitud emb. > p99, campos distintos
      E2d  sobreagregación residual
  E3  Error de granularidad          humano = 3, sistema unió como proceso específico
  E4  Error de granularidad inverso  humano ≥4, sistema los pone en macros distintos
  E5  Error de nivel puro            identidad correcta, piso jerárquico incorrecto

RAMA 2 — el humano pudo decidir (S0) y el sistema ABSTUVO:
  E6  Abstención excesiva            (documento adscribible que el sistema no adscribe)

RAMA 3 — el humano NO pudo decidir (S2) y el sistema NO abstuvo:
  E7  Sobreconfianza                 (el sistema afirma donde no hay evidencia)
      Nota: E7 no es automáticamente un error del sistema; puede ser un acierto si el
      referente externo confirma la adscripción. Se subdivide con el ancla:
      E7a  sobreconfianza refutada por el ancla   → error
      E7b  adscripción confirmada por el ancla    → NO es error; es hallazgo (el sistema
           ve algo que el humano no ve con 1.800 caracteres)

RAMA 4 — humano S1 (solo pudo el macro):
  E8  Indeterminación de granularidad: se reporta como región de incertidumbre del
      constructo, no como error del sistema. Es el hallazgo del §11-F2.

RAMA 5 — errores temporales (unidad: trayectoria, no par):
  E9   inicio tardío / E10 inicio temprano (contra ancla, ±90d)
  E11  reactivación no detectada  / E12 reactivación falsa
  E13  cierre prematuro (sistema cierra, el ancla o la cobertura posterior lo desmienten)
  E14  cierre omitido (ancla documenta cierre, sistema mantiene abierto)

TRANSVERSAL (no es una rama; es un eje aplicado a TODO el árbol, determinado por A3):
  X1  Error atribuible a la anotación: se marca SOLO cuando el árbitro ciego A3, sin ver
      las respuestas de A1/A2, emite una etiqueta que coincide con la salida del sistema y
      difiere de la etiqueta reconciliada. Es una determinación de un tercero, no un
      autoinforme, y por ser un EJE (no la última hoja de una cascada) es alcanzable en
      cualquier categoría.
  X2  Error atribuible a la extracción upstream: se marca cuando la columna LLM usada por
      el sistema es verificablemente incorrecta contra el texto (verificación humana sobre
      una submuestra de 100 documentos).
```

### 8.2 Cómo se evita la circularidad

- Ninguna variable de clasificación proviene de un autoinforme del anotador cuyo error se
  explica (I8). `B` (base de decisión) y `confianza` se usan como **desenlaces** en un
  análisis separado ("¿los desacuerdos se concentran en ítems decididos solo con titular?"),
  nunca como predictores de la categoría de error.
- El eje X1 se determina por un **tercero ciego**, y su posición como eje —no como hoja
  terminal de una cascada ordenada— garantiza alcanzabilidad. En el intento anterior "error
  del anotador" era inalcanzable porque las reglas previas consumían todos los casos.
- Test de alcanzabilidad obligatorio (V9): un caso sintético por hoja y por combinación
  hoja×eje. Se reporta la tabla completa de frecuencias, incluidas las hojas con 0.
- La clasificación se implementa en código puro y se ejecuta **una sola vez** sobre datos
  sellados. Está prohibido reordenar reglas después de ver la distribución.

### 8.3 Análisis cualitativo estructurado

Para las 3 categorías más frecuentes y las 2 más costosas: 10 ejemplos cada una,
seleccionados por muestreo aleatorio dentro de la categoría (no por interés), con ficha de
diagnóstico. Sirve para la discusión, no como evidencia.

---

## 9. PRUEBAS DE ROBUSTEZ

Todas con la métrica primaria \(hB^3\)-F, más las específicas del apartado. Se reporta la
distribución, no la mejor corrida.

| # | Perturbación | Protocolo | Estadístico | Umbral preinscrito |
|---|---|---|---|---|
| R1 | Semillas | 10 semillas | \(hB^3\) medio par a par entre corridas (estabilidad interna) y sd de la métrica primaria | estabilidad par a par ≥ 0,70; sd ≤ 0,03 |
| R2 | Orden de documentos | 10 permutaciones (crítico en modelos incrementales/rolling) | ídem | ídem R1 |
| R3 | Remuestreo bootstrap de documentos | 200 réplicas, bloque por caso ancla | IC95% de todas las métricas | — |
| R4 | Eliminación de medios (leave-one-medium-out) | por cada medio con ≥5% del corpus; y además eliminación del medio dominante | Δ número de procesos; Δ hB³-F; Δ error de inicio | Δ nº procesos ≤ 25%; Δ hB³-F ≤ 0,05 |
| R5 | Cambio de ventana temporal | ventanas de 12/24/36/48 meses; y corpus recortado a 2005–2020 | curva de la métrica primaria vs ventana | ranking de sistemas invariante |
| R6 | Degradación de columnas LLM | enmascarar `proyecto` 0/25/50/75/100%; ruido en `lugar` 0/10/20/30%; permutar `actor` 10/20% | curva de degradación; pendiente en el origen | la pendiente cuantifica la dependencia upstream; se reporta como resultado central, no como anexo |
| R7 | Corpus truncado en el tiempo (**prueba prospectiva**) | ajustar/ejecutar con datos ≤ 2018-12; evaluar en 2019–2026 | (a) recall de adscripción de documentos futuros al proceso correcto; (b) AUC de "procesos declarados abiertos reciben cobertura futura"; (c) tasa de cobertura futura en procesos declarados cerrados | (b) AUC ≥ 0,65; (c) tasa en cerrados < tasa en abiertos con IC disjunto |
| R8 | Submuestreo del corpus | 50%, 70%, 85% de documentos | Δ nº procesos y Δ métrica primaria; ¿el sistema es estable a densidad de cobertura? | Δ hB³-F ≤ 0,07 al 70% |
| R9 | Duplicados y casi-duplicados | inyectar 5% de casi-duplicados (misma nota en dos medios) | ¿se fusionan o crean procesos espurios? | ninguno debe generar proceso nuevo |
| R10 | Cambio de anotador | comparar métricas calculadas con el gold de A1 vs el de A2 vs el reconciliado | Δ métrica primaria entre referentes | si Δ > 0,05, el ranking depende del anotador y se reporta |
| R11 | Sensibilidad a los pesos jerárquicos | 3 conjuntos de pesos (§6.1) | ¿cambia el ranking? | si cambia, no hay ranking robusto |
| R12 | Sensibilidad al umbral de silencio | 12/18/24/36 meses en la definición de reactivación | F1 vs umbral | conclusión debe sostenerse en ≥3 de 4 |

---

## 10. AMENAZAS A LA VALIDEZ

### 10.1 Validez de constructo (la amenaza dominante)

**El "proceso" no tiene referente observable indiscutible.** Es la amenaza más grave y no se
elimina; se acota y se hace medible.

- *Manifestación*: 23 de 46 juicios de identidad se movieron al cambiar la escala. Eso
  significa que parte de la señal medida era la escala, no el mundo.
- *Mitigaciones*: (a) definición jerárquica de tres pisos con criterios operativos y
  ejemplos; (b) reporte de acuerdo **por frontera** (κ para 5|4-3-2-1, 5-4|3-2-1,
  5-4-3|2-1, 5-4-3-2|1) en lugar de un κ único que promedia fronteras fáciles y difíciles;
  (c) el eje de suficiencia S separa "no sé" de "nivel intermedio"; (d) triangulación con un
  referente **no discursivo** (expediente administrativo/judicial), cuyo criterio de
  identidad es institucional y verificable; (e) preinscripción de que si el κ de la frontera
  4/3 es < 0,40, la conclusión del paper cambia de "el sistema reconstruye procesos" a "el
  nivel de proceso específico no es intersubjetivamente estable en este corpus", que es un
  hallazgo sustantivo.
- *Amenaza de reificación*: el gold ancla define proceso por lo que la institucionalidad
  registra. Un conflicto sin expediente no existe para ese gold. Se reporta la fracción del
  corpus no anclable y se caracteriza sociológicamente (qué tipo de conflicto queda fuera:
  probablemente disputa sin proyecto tramitado, conflicto laboral-ambiental, resistencia
  territorial preventiva). Esto es una limitación **y** un resultado.
- *Amenaza de que las métricas midan la ontología*: hB³ con pesos jerárquicos incorpora una
  teoría de la gravedad relativa de los errores. Análisis de sensibilidad obligatorio (R11).

### 10.2 Validez interna

| Amenaza | Mitigación |
|---|---|
| Ajuste implícito contra TEST | congelamiento de hiperparámetros (H_D), límite de 3 corridas registradas, HOLDOUT de una sola apertura |
| Fuga de cegamiento | I5, V5, `preflight_hoja.py`, claves fuera del repositorio |
| Contaminación del investigador-anotador | log de inspección, A2 solo en ítems no quemados, % de TEST quemado reportado |
| Circularidad anclas↔gold | A11; si el sistema usa semisupervisión con casos conocidos, esos casos **no** pueden estar en TEST; el HOLDOUT contiene un macroproceso sin proyecto único (Litio) precisamente para romper este atajo |
| Selección de resultados (cherry-picking de semillas/configuraciones) | se reporta la distribución de las 10 semillas; la mediana es el valor oficial |
| Multiplicidad | Holm–Bonferroni sobre la familia confirmatoria; el resto explícitamente exploratorio |
| Dependencia entre ítems (documentos del mismo caso) | bootstrap agrupado por caso ancla; modelos con efecto aleatorio por caso |
| Efectos de orden y fatiga en la anotación | orden aleatorizado por anotador, lotes ≤60, ítems repetidos, análisis de deriva |

### 10.3 Validez externa

| Amenaza | Tratamiento |
|---|---|
| **Sesgo de cobertura mediática**: la prensa observa lo noticiable, no el proceso | Es la amenaza estructural del corpus. (a) El "silencio" mediático se distingue conceptualmente del silencio del proceso usando el ancla: se define **silencio de cobertura** (no hay notas) vs **inactividad documentada** (no hay hitos), y se reporta la matriz 2×2 de los cuatro casos. (b) Se cuantifica la asimetría: % de hitos administrativos con ≥1 nota en ±30 días, por tipo de hito y por año. Esperable: los rechazos y fallos tienen cobertura, las adendas no. (c) Toda métrica temporal se reporta condicionada a la existencia de cobertura, y el sesgo de inicio se declara como propiedad del medio. (d) La reactivación se evalúa por separado en casos con y sin hitos documentados en el silencio: si el sistema solo detecta reactivaciones que la prensa anuncia, no está reconstruyendo el proceso, está siguiendo la prensa — y ese es un resultado que este diseño puede establecer. |
| **Sesgo de selección del corpus**: 3.742 notas obtenidas con una estrategia de búsqueda | Se documenta la estrategia (consultas, medios, ventanas). Se estima la cobertura con **captura-recaptura**: para 5 casos ancla se hace una búsqueda exhaustiva independiente (archivo del medio + Google + biblioteca) y se estima la fracción del universo de notas que el corpus contiene. Se reporta ese porcentaje. Si es < 60% en algún caso, se declara que las métricas de completitud de trayectoria no son interpretables para ese caso. |
| Un solo país, un solo sector, un solo idioma | El claim se limita explícitamente a prensa chilena de transición energética 2000–2026. Se identifica qué partes del diseño son transferibles (el aparato probatorio) y qué partes no (los expedientes ancla dependen del SEIA chileno). Se propone una réplica mínima como trabajo futuro, sin insinuar generalidad. |
| Casos conocidos son atípicos (grandes, judicializados, mediáticos) | La evaluación no se limita a ellos: I-PAR muestrea el universo; el residuo no anclable se evalúa con gold de consenso; se reporta el desempeño desagregado en anclado vs no anclado, y la brecha entre ambos es una medida directa de esta amenaza. |
| Concentración temporal de la cobertura | Estratificación por año en el muestreo; reporte de métricas por período (2000–2009, 2010–2017, 2018–2026). |

### 10.4 Dependencia de anotaciones LLM upstream

Amenaza específica y grave: `proyecto` (79,7%), `lugar` (98,5%), actores y tipo de acción
(100%) fueron producidos por un LLM. Tres problemas distintos:

1. **Error de extracción**: se estima con verificación humana sobre una muestra aleatoria de
   150 documentos por campo (precisión, recall, y tipo de error). Sin esta cifra, ninguna
   métrica que dependa de esos campos es interpretable. Costo: ~8 horas. **No es opcional.**
2. **Circularidad evaluativa**: un LLM no puede validar agrupamientos que se apoyan en
   columnas producidas por LLM (§4.5). El gold ancla es externo, y por eso rompe la
   circularidad.
3. **Dependencia de desempeño**: cuantificada por R6 y A2. Si al enmascarar `proyecto` el
   desempeño cae a nivel de D3, el sistema es un envoltorio de la extracción LLM y el claim
   debe reformularse: la contribución sería del pipeline de extracción, no del modelo de
   procesos. Ese es un hallazgo publicable si se dice así.
4. **Cobertura desigual**: el 20,3% sin `proyecto` no es aleatorio (probablemente notas de
   política nacional, editoriales, y conflictos sin proyecto tramitado). Se caracteriza y
   todas las métricas se reportan desagregadas por presencia/ausencia de `proyecto`. La
   subpoblación sin proyecto es donde el sistema puede realmente aportar sobre B1, y por eso
   se dimensiona la muestra para tener potencia **dentro** de ella (mínimo 150 ítems).

### 10.5 Validez estadística

| Amenaza | Tratamiento |
|---|---|
| Tratar una muestra de conveniencia como probabilística | I2: \(\pi_h\) declarado, estimador HT, estrato de soporte completo |
| Ignorar el agrupamiento (documentos del mismo caso) | bootstrap por bloques y modelos con efecto aleatorio por caso ancla; los grados de libertad efectivos son ≈ nº de casos (16), no nº de documentos |
| Potencia insuficiente disfrazada de nulo | análisis de potencia preinscrito; se declara la mínima diferencia detectable (MDE ≈ 0,08 en proporciones, ≈0,05 en hB³-F apareado) y todo nulo se acompaña de su MDE |
| Multiplicidad y p-hacking | familia confirmatoria cerrada y preinscrita, Holm; comparaciones múltiples de baselines controladas con el método de Dunnett contra el sistema propuesto |
| Métricas sin incertidumbre | prohibido reportar cualquier métrica sin IC95% |
| Métricas degeneradas | reporte obligatorio de D1, D2, D3 junto a cada métrica |
| Sobreinterpretación de diferencias pequeñas | umbral de relevancia preinscrito (0,03 en hB³-F) distinto del umbral de significación |

---

## 11. CRITERIOS DE FRACASO PREINSCRITOS

Se evalúan en TEST y se confirman en HOLDOUT. Cada uno especifica la consecuencia editorial,
no solo el número. Se declaran **antes** de la primera corrida y se cumplen.

### F1 — Empate con un baseline trivial (fracaso de contribución)

Si el límite inferior del IC95% bootstrap (agrupado por caso) de la diferencia apareada
\(hB^3\text{-}F_1(\text{sistema}) - \max(hB^3\text{-}F_1(B1,B2,B3))\) **no supera 0,03**
sobre el conjunto anclado de TEST, **y** tampoco lo supera en la subpoblación sin `proyecto`
(donde el margen exigido baja a 0,05 por menor n), entonces:

> el enfoque no aporta sobre agrupamiento por nombre de proyecto y territorio-ventana. El
> paper se reescribe como resultado negativo: "la reconstrucción de procesos en este corpus
> es reducible a normalización de nombres de proyecto". Título y abstract lo dicen.

### F2 — El constructo no es intersubjetivamente estable (fracaso de medición)

Si el κ de Cohen ponderado en la **frontera proceso específico / macroproceso** (dicotomía
5-4 | 3-2-1) entre A1 y A2 es **< 0,40** en TEST, o si el % de ítems con
`S1` (solo decidible al nivel macro) supera **35%**:

> el nivel "proceso específico" no es medible con prensa y este material. Se abandona toda
> métrica a ese nivel; el sistema se evalúa exclusivamente a nivel de macroproceso, y el
> paper reporta como hallazgo principal que la prensa no soporta individuación de procesos
> específicos. No se reporta ningún número de identidad a nivel de proceso específico.

### F3 — La abstención no ordena nada (fracaso del mecanismo de selectividad)

Si la curva riesgo–cobertura del sistema no está estrictamente por debajo de la de D5
(abstención aleatoria de igual tasa) con IC95% disjunto en al menos **dos** de las tres
coberturas preinscritas (90/75/50%), o si E-AURC ≥ 0 dentro del IC95%:

> el mecanismo de abstención no distingue casos difíciles de fáciles. Se retira la
> abstención de los claims del paper y se reporta como componente no funcional. No se
> reporta ninguna "tasa de abstención" como logro.

### F4 — Inestabilidad estructural

Si la estabilidad par a par (hB³ entre corridas) es **< 0,70** ante 10 semillas o 10
permutaciones de orden, **o** si la eliminación de un único medio cambia el número de
procesos en **> 25%**:

> el sistema no identifica una estructura del corpus, sino una de sus muchas
> parametrizaciones. Ningún resultado de identidad es reportable. Se reporta la inestabilidad
> como resultado.

### F5 — Dependencia total de la extracción upstream

Si al enmascarar el 100% de `proyecto` (A2) el hB³-F cae por debajo del percentil 95 de la
distribución nula de D3, o cae más de **0,25** respecto al sistema completo:

> el sistema es un envoltorio del pipeline de extracción LLM. El claim se traslada al
> pipeline de extracción y se retira del modelo de procesos.

### F6 — Sin poder prospectivo

Si en R7 (corpus truncado en 2018) el AUC de "procesos declarados abiertos reciben cobertura
en 2019–2026" es **< 0,65**, o si la tasa de cobertura posterior en procesos declarados
cerrados no es menor que en los abiertos con IC95% disjunto:

> las declaraciones de apertura y cierre no tienen contenido empírico. Se retiran los claims
> de cierre y de estado del proceso.

### F7 — Reactivación no detectable

Si el F1 de detección de reactivación con τ=180 días es **< 0,50** contra el gold ancla, o si
el baseline trivial de reactivación (misma `proyecto` tras ≥18 meses) no es superado por
**> 0,05** en F1:

> la detección de reactivación no es una contribución. Se retira del abstract.

### F8 — Cobertura del gold insuficiente para cualquier afirmación

Si los expedientes ancla vinculan **< 12%** del corpus, o si la estimación por
captura-recaptura indica que el corpus contiene **< 50%** de las notas existentes en la
mayoría de los casos ancla:

> no hay base empírica para métricas de completitud de trayectoria. El paper se limita a
> métricas de identidad y consistencia, y declara la incompletitud.

### F9 — Fracaso del protocolo (invalida la corrida, no el sistema)

Si cualquiera de los validadores V1–V10 falla en la corrida confirmatoria, o si se detecta
que el anotador tuvo acceso a la salida del sistema, o si el % de TEST quemado por
inspección supera 10% sin promoción de un nuevo TEST:

> la corrida se declara inválida y se repite con nuevo TEST. **No** se reportan sus números
> "con una advertencia". Un resultado obtenido con cegamiento roto no se reporta.

### 11.1 Qué NO cuenta como fracaso

Para evitar el fracaso oportunista: un hB³-F bajo en términos absolutos (p. ej. 0,55) **no**
es fracaso si supera a todos los baselines por márgenes con IC disjunto y el gold tiene
acuerdo humano limitado — un techo humano bajo es un techo, no un fallo del sistema. Por eso
se reporta siempre el **desempeño humano** (A2 evaluado contra el gold reconciliado) como
techo empírico, y toda métrica del sistema se reporta también **normalizada por ese techo**.

---

## Apéndice A — Tabla de correspondencia lección → mecanismo que la vuelve imposible

| Lección del intento anterior | Mecanismo estructural |
|---|---|
| Etiqueta imposible de emitir sin conocer el mecanismo ("fragmentación falsa" 0/104) | I1 + V1 (términos prohibidos); las categorías de error son **derivadas**, §8 |
| Estrato construido con aristas del sistema, 0,4–2% del universo | I2 + V2; estrato de soporte aleatorio obligatorio; estimador HT; el estrato de aristas se reporta como precisión **condicional** |
| Abstención por documento preguntada por pares | I3 + instrumento I-SUF separado, unidad documento; métricas de abstención §6.5 por documento |
| 1.000 vs 6.000 caracteres entre sistemas | I4 + V4; la hoja se genera del corpus, no del sistema; longitud idéntica por construcción |
| IDs reales en la hoja y asignaciones en el mismo repositorio | I5 + V5; `sid` = HMAC con clave fuera del repositorio; mapa cifrado; apertura en Fase I |
| Par con ambos textos vacíos que recibió veredicto | V4 bloquea; instrumento `solo_titular` separado; campo obligatorio "base de la decisión" |
| Variable independiente auto-asignada; "error del anotador" inalcanzable | I8 + I9 + V8 + V9; X1 determinado por árbitro ciego y modelado como **eje**, no como hoja final |
| Codebook de 4 categorías sin nivel intermedio; acuerdo al 50% en la frontera | I7; escala de 5 niveles con jerarquía explícita + eje S ortogonal; κ reportado **por frontera**; F2 preinscrito |
| "Acuerdos inter-evaluador" que eran entre LLMs | I10 + V10; `annotator_type` obligatorio; compilación falla si una tabla IAA contiene `llm` |
| Árbitro expuesto a una corrida previa por ruta no única | I6 + V6; `runs/<UTC>_<run_id8>/` con `O_EXCL`; carpeta de arbitraje por whitelist con `sid` re-cifrados |

## Apéndice B — Orden de ejecución mínimo viable (si el tiempo es escaso)

Prioridad estricta, cada bloque es publicable por sí mismo:

1. **Bloque 1 (30 h)**: verificación del error de extracción LLM (§10.4.1) + baselines
   B1–B3 + D1–D3 + métricas §6.1 sobre 6 expedientes ancla. Ya permite responder F1 y F5.
2. **Bloque 2 (60 h)**: I-SUF + I-PAR con muestreo HT sobre TEST; tasas poblacionales de
   fragmentación/sobreagregación; curvas riesgo-cobertura. Responde F3.
3. **Bloque 3 (40 h)**: I-TRAY + reactivación + R7 prospectivo. Responde F6, F7.
4. **Bloque 4 (40 h)**: ablaciones A2/A3/A5/A6/A8 + robustez R1/R2/R4. Responde F4.
5. **Bloque 5**: HOLDOUT, una sola vez.

Sin el Bloque 1 no hay paper. Con solo el Bloque 1, hay un paper honesto y corto.

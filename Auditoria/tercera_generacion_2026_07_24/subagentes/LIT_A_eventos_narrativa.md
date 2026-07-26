# LIT_A — Estado del arte: detección de eventos, cadenas de historias, temas dinámicos y narrativa computacional

**Rol:** revisión bibliográfica verificable. No propone arquitectura ni critica el sistema local.
**Fecha de compilación:** 2026-07-25.
**Marcas de fiabilidad:** `[VERIF]` = verificada esta sesión (URL, o venue+año leído en fuente); `[MEM]` = recordada, no verificada esta sesión; `[DUDA]` = incierta, tratar como pista, no como cita.

**Criterio de relevancia usado** (contexto, no objeto de esta revisión): corpus de ~3.7k noticias en español (Chile, 2000–2026), procesos de 5–15 años, sin gold standard, con embeddings + BERTopic + atributos extraídos por LLM. Toda la revisión se orienta a: *¿cómo se evalúa esto sin gold standard, a horizonte de década, en miles (no millones) de documentos, y en español?*

---

## 0. Mapa del terreno en una página

Seis literaturas resuelven tareas parecidas con unidades de análisis distintas. La confusión entre ellas es la fuente principal de errores de diseño y de evaluación.

| Literatura | Unidad de análisis | Horizonte típico | Evaluación canónica | Escala típica |
|---|---|---|---|---|
| TDT / FSD | *topic* = evento semilla + todo lo que se le sigue | días–meses | detección: miss/false-alarm, C_det normalizado, DET curves | 10^4–10^5 docs anotados |
| Event detection en streams | mención de evento / cluster de documentos | horas–días | F1 de clustering, P/R sobre eventos anotados | 10^5–10^8 (social media) |
| Storyline / timeline summarization | cadena de eventos ordenada + resumen por fecha | semanas–años | ROUGE, date-selection F1, alignment-based ROUGE | 10^2–10^4 docs por tema |
| Dynamic topic models | tópico (distribución de palabras) que evoluciona | años–siglos | perplexity, coherencia (NPMI/C_v), topic quality, estabilidad | 10^3–10^6 |
| Event coreference / entity resolution | par de menciones (within/cross-doc) | atemporal | MUC, B³, CEAF, BLANC, CoNLL-F1, LEA | 10^2–10^3 docs anotados |
| Narrativa computacional / sociología | actor–acción–objeto (SVO), secuencia, red | años–décadas | validez de constructo, no métricas automáticas | 10^2–10^4 (codificación humana) |

**La brecha central para un corpus como el descrito:** las tres primeras familias tienen métricas automáticas pero suponen gold standard; la última tiene la unidad de análisis correcta (proceso largo, actores, secuencia) pero *no tiene tradición de evaluación automática* — su validación es interpretativa e inter-codificador. No existe, hasta donde pude verificar, un benchmark establecido para "reconstrucción de procesos de 10+ años desde prensa".

---

## 1. Topic Detection and Tracking (TDT) y First Story Detection

### 1.1 Qué era el programa

TDT fue un programa de evaluación financiado por DARPA y coordinado por NIST/LDC, con estudio piloto y evaluaciones anuales abiertas y competitivas. Sus cinco tareas fueron: **Topic Tracking, Link Detection, Topic Detection, First Story Detection (New Event Detection) y Story Segmentation** `[VERIF]` (Allan, ed., *Topic Detection and Tracking: Event-based Information Organization*, Kluwer, 2002; caps. 1 y 2 accesibles en link.springer.com/chapter/10.1007/978-1-4615-0933-2_1 y .../_2; "Topic Detection and Tracking Evaluation Overview", NIST, https://www.nist.gov/publications/topic-detection-and-tracking-evaluation-overview).

**Unidad de análisis: el *topic*, definido como "un evento semilla más todo lo directamente relacionado con él".** Esto es central y a menudo se olvida: TDT no modelaba temas en el sentido de LDA, sino *eventos con estela*. Es la definición operativa más cercana a "un conflicto socioambiental" que produjo la tradición de IR — y aun así está calibrada en escala de semanas, no de década.

Corpus: TDT-Pilot, TDT2, TDT3, TDT4, TDT5. TDT4 cubre inglés, árabe y chino, con ~100.000 documentos (~91.000 historias) y ~114.000 anotaciones de tópico, usados en las evaluaciones 2002–2003 `[VERIF]` (LDC catalog LDC2005T16, https://catalog.ldc.upenn.edu/LDC2005T16).

### 1.2 Cómo se evaluaba — lo importante

TDT modeló **todas** sus tareas como tareas de detección binaria, no de clustering ni de generación. Consecuencias metodológicas:

- Métrica primaria: coste de detección normalizado, combinando **probabilidad de miss** y **probabilidad de falsa alarma** ponderadas por costes y por la prior del tópico; se reportaba tanto la curva DET completa (tradeoff) como un punto de operación seleccionado `[VERIF]` (Fiscus & Doddington, "Topic Detection and Tracking Evaluation Overview", en Allan (ed.) 2002; resultados 1999 en https://www.isca-archive.org/icslp_2000/fiscus00_icslp.pdf).
- Anotación exhaustiva por tópico: LDC anotaba, para cada tópico definido, todas las historias del corpus como on-topic / off-topic / brief. Esto es lo que hace posible calcular miss y false alarm — y es exactamente lo que **no** existe en un corpus sin gold standard.
- La ponderación por la prior del tópico (los tópicos son eventos raros) es lo que impide que un sistema trivial que dice "nada es nuevo" gane. Sin esa corrección, cualquier métrica de accuracy es inútil en detección de eventos raros. **Lección transferible aunque no haya gold standard: cualquier evaluación propia debe estar normalizada por la rareza del evento buscado.**

### 1.3 Qué fracasó y por qué

- **First Story Detection es el punto donde el programa chocó con un techo.** Allan, Lavrenko & Jin, *First Story Detection in TDT is Hard*, CIKM 2000, pp. 374–381 `[VERIF]` (ACM DL 10.1145/354756.354843; PDF CIIR ir-206). El argumento del paper (según el título, el consenso posterior y las citas que sí verifiqué) es que los métodos basados en similitud léxica tienen un límite superior de rendimiento estructural, no de ingeniería: las historias nuevas se parecen léxicamente a las viejas del mismo dominio. **No pude extraer las cifras exactas del techo reportado** — el PDF no fue parseable en esta sesión; ver §"Lo que NO pude verificar". No cito números.
- Diagnóstico recurrente en la literatura posterior sobre por qué TDT no escaló al problema de procesos largos `[VERIF]` (recogido, entre otros, en revisiones de event detection y en trabajos de detección de anomalías que aplican TDT, p. ej. arXiv:2203.08144): (a) los scores de similitud son sensibles al ruido, de modo que alta similitud no implica mismo evento; (b) **la técnica clasifica mal cuando el lapso temporal del evento es largo** — este es el punto que más directamente afecta a un horizonte de 10–15 años; (c) el umbral de decisión es arbitrario y no hay forma principiada de fijarlo sin datos anotados.
- Razón institucional del agotamiento: TDT era un programa de evaluación cerrado, con corpus licenciados por LDC y con tópicos de escala noticiosa (semanas). Cuando el interés se desplazó a redes sociales (2009–2015), la comunidad migró a event detection en Twitter, donde el volumen permitía métodos estadísticos y la anotación exhaustiva ya era imposible; el aparato de evaluación de TDT no sobrevivió a ese cambio de escala. `[MEM]` — es mi lectura del arco histórico, no una afirmación tomada de un paper específico verificado esta sesión.

### 1.4 Qué es aprovechable y qué no

**Aprovechable:**
1. La definición operativa de *topic* = evento semilla + estela. Es la definición de "caso" (Dominga, Alto Maipo) que otras literaturas no dan.
2. El marco miss/false-alarm con ponderación por prior, como *forma* de reportar resultados aunque el gold standard sea parcial y construido a mano sobre unos pocos casos.
3. La distinción tracking (dado un semilla, seguirlo) vs. detection (descubrir sin semilla). Con 5 casos conocidos, el problema real es **tracking**, que es sustancialmente más fácil y mejor entendido que detection.

**No aprovechable:**
- Los corpus TDT (inglés/árabe/chino; ninguno español, ninguno con horizonte de década).
- Los umbrales y puntos de operación publicados: no transfieren entre corpus ni entre idiomas.
- La suposición de que existe anotación exhaustiva on-topic/off-topic.

---

## 2. Event Detection y Event Evolution en streams de noticias

### 2.1 La bifurcación post-TDT

Después de TDT la literatura se parte en dos ramas que casi no se hablan:

**(a) Event detection en redes sociales.** Domina 2010–2022. Volumen masivo, señal ruidosa, foco en detección en tiempo real y en crisis. Revisión de referencia: *Event Detection from Social Media Stream: Methods, Datasets and Opportunities*, arXiv:2306.16495 (2023) `[VERIF]` (https://arxiv.org/abs/2306.16495). Datasets típicos: CrisisMMD, colecciones de Twitter por evento `[VERIF]` (mencionados en la literatura recuperada). **Irrelevante para el caso de uso:** supone millones de documentos, ventanas de horas, y eventos puntuales, no procesos.

**(b) Clustering de streams de noticias (news event clustering).** Esta rama sí es directamente relevante y además tiene español.

### 2.2 El hilo que sí importa: clustering multilingüe de noticias

- **Miranda et al., "Multilingual Clustering of Streaming News", EMNLP 2018** `[VERIF]` (https://aclanthology.org/D18-1483/). Clustering online de un stream multilingüe en clusters monolingües y cross-lingües, descubriendo el número de clusters de forma incremental. **El dataset asociado contiene 33.807 noticias en inglés, español y alemán, etiquetadas por idioma y por historia; 20.803 en train y 13.004 en test** `[VERIF]` (cifras recuperadas de la literatura derivada esta sesión; conviene reconfirmar contra el paper original antes de citarlas en la tesis).
  - **Esto es lo más cercano a un gold standard público de agrupamiento de noticias por historia que existe en español.** Es el recurso más aprovechable de todo este lote para calibrar o validar externamente un clusterizador.
  - Unidad de análisis: *story* (historia), no *event mention*. Coincide mejor con "un episodio del conflicto" que con "un evento" atómico.
  - Métricas: F1 de clustering estándar (BCubed / precisión-recall de pares) sobre las etiquetas de historia. `[MEM]` — el detalle exacto de qué variante de F1 usan no lo verifiqué.
- **Linger & Hajaiej, "Batch Clustering for Multilingual News Streaming", Text2Story @ ECIR 2020** `[VERIF]` (arXiv:2004.08123). Evalúa sobre el dataset de Miranda; muestra que un enfoque por lotes compite con el online.
- **Simplifying Multilingual News Clustering Through Projection From a Shared Space** (2022) `[VERIF]` (arXiv:2204.13418): proyección desde un espacio de embeddings compartido, evaluado también sobre Miranda. Confirma que el dataset de Miranda es el benchmark de facto de esta subárea.
- **Event-Driven News Stream Clustering using Entity-Aware Contextual Embeddings** (EACL 2021) `[VERIF]` (referencia recuperada; https://www.researchgate.net/publication/355429954). Muestra que **las entidades importan más que el texto** para separar eventos que comparten vocabulario. Directamente pertinente: un corpus donde el proyecto se extrae en 79,7% y el lugar en 98,5% ya tiene precisamente las señales de entidad que esta línea encontró decisivas.
- Estado 2025–2026: *Advanced News Event Clustering via Topic Enhanced Modeling with Multi-Aspect Contrastive Learning*, CIKM 2025 `[VERIF]` (ACM DL 10.1145/3746252.3760792); *Hierarchical Level-Wise News Article Clustering via Multilingual Matryoshka Embeddings* (2025) `[VERIF]` (arXiv:2506.00277). Ambos siguen evaluando sobre benchmarks de clustering de noticias con etiquetas de historia; **la jerarquía de granularidad (nota → evento → historia → tema) es el problema abierto que ambos nombran** — que es exactamente el problema de "episodio vs. conflicto".

### 2.3 Event evolution

La literatura de *event evolution* (grafos donde nodos son eventos y aristas son relaciones de evolución/causalidad/precedencia) nunca consolidó un benchmark comparable. `[MEM]` Cada trabajo construye su propio grafo y lo evalúa con juicio humano ad hoc sobre unos pocos casos, o con métricas de calidad de cadena definidas por el propio paper. Este es un rasgo estructural, no accidental: no hay acuerdo sobre qué es una arista correcta entre dos eventos.

### 2.4 Limitaciones para el caso de uso

- Todo el aparato supone **ventanas deslizantes cortas**; la decisión de "cerrar" un cluster tras N días es un hiperparámetro central. Con procesos de 10–15 años que se reactivan tras años de silencio, ese mecanismo es el que falla primero.
- Con ~3.700 documentos y ~5 casos, los clusters de interés tendrán centenares de documentos y años de hueco. El régimen estadístico es el opuesto al de la literatura (muchos clusters pequeños y densos en el tiempo).
- No hay métrica establecida para "el cluster corresponde a un proceso social", solo para "el cluster corresponde a una historia noticiosa".

---

## 3. Storyline Detection, story chains, news threading y timeline summarization

### 3.1 Cadenas coherentes

- **Shahaf & Guestrin, "Connecting the Dots Between News Articles", KDD 2010** `[VERIF]` (referencia recuperada; https://www.researchgate.net/publication/220813703). Formula la búsqueda de una cadena coherente entre dos artículos como un problema de **programación lineal** sobre features a nivel de palabra, con dos conceptos formales: **coherencia** y **cobertura**, definidos sobre una cadena acotada por dos extremos que especifica el usuario `[VERIF]`.
- **Metro Maps / Information Cartography** (Shahaf, Guestrin, Horvitz; y "Trains of Thought", "Metro Maps of Science" KDD 2012) `[VERIF]` (ACM SIGWEB Newsletter 10.1145/2451836.2451840; ACM DL 10.1145/2339530.2339706). Extiende de cadena lineal a **estructura narrativa multi-hilo** con líneas que se cruzan — la metáfora del plano de metro. Es la formalización más adecuada que conozco para "un conflicto tiene varias líneas paralelas (judicial, ambiental, política, comunitaria) que se cruzan en momentos clave".
- **Punto crítico de evaluación:** el enfoque produce narrativas *matemáticamente óptimas*, pero **evaluar su calidad sigue siendo un problema abierto** `[VERIF]` (así lo caracteriza la literatura reciente sobre extracción de narrativas, p. ej. *LLM-as-a-Judge Approaches as Proxies for Mathematical Coherence in Narrative Extraction*, Electronics 14(13):2735, 2025, doi:10.3390/electronics14132735). Ese mismo trabajo propone **LLM-as-a-judge como proxy de coherencia narrativa** — la tendencia 2025 dominante ante la ausencia de gold standard.
  - Nota metodológica importante: la coherencia de Shahaf es una propiedad **interna** de la cadena (definida sobre el propio corpus), no requiere gold standard. Es un criterio de optimización, no de validación. Confundir ambos es el error clásico.

### 3.2 Timeline summarization (TLS)

Esta es la subárea con la evaluación más madura del lote.

- **Métricas estándar:** (a) **alignment-based ROUGE** (Martschat & Markert, "Improving ROUGE for Timeline Summarization", EACL 2017) `[VERIF]` (https://aclanthology.org/E17-2046/): alinea eventos de la timeline predicha con los de la timeline de referencia según cercanía de fechas y similitud de descripciones, y luego computa ROUGE con penalización por alineaciones distantes; (b) **date selection F1** (¿acertó el sistema en qué fechas son las importantes?) `[VERIF]`.
  - **La métrica de date-F1 es conceptualmente la más transferible al problema de procesos largos:** "¿el sistema identifica los mismos hitos que un experto?" es una pregunta que se puede responder con un gold standard *pequeño y construible a mano* (los 10–20 hitos de Dominga), sin anotar 3.700 documentos.
- **Benchmarks:** Timeline17 y Crisis (clásicos, inglés) `[MEM]`; **CrisisLTLSum** (arXiv:2210.14190) `[VERIF]`, extracción y resumen de timelines de crisis locales; **CNTLS**, benchmark chino abstractivo/extractivo `[VERIF]` (arXiv:2105.14201). **No verifiqué la existencia de ningún benchmark de TLS en español.**
- **Estado 2024–2026:**
  - *Incremental Timeline Summarization Leveraging Large Language Models*, ACL 2024 `[VERIF]` (https://aclanthology.org/2024.acl-long.390.pdf).
  - *DTELS: Towards Dynamic Granularity of Timeline Summarization* (2024) `[VERIF]` (arXiv:2411.09297). Propone un benchmark cuya idea central es que **la granularidad correcta de una timeline no es única** y debe ser un parámetro; evalúa en varias dimensiones (informatividad, consistencia de granularidad, factualidad, coherencia). **No pude extraer del PDF el tamaño exacto del corpus ni los idiomas** — el parseo falló; no cito cifras.
  - *Just What You Desire: Constrained Timeline Summarization with Self-Reflection* (2024) `[VERIF]` (arXiv:2412.17408): timelines condicionadas a una restricción del usuario (p. ej. "solo lo relativo al actor X").
  - *TimelineReasoner* (2025–26) `[VERIF]` (arXiv:2605.12518, recuperado en búsqueda; no verifiqué su contenido).

### 3.3 Qué es aprovechable y qué no

**Aprovechable:**
1. **Date-selection F1 contra hitos anotados a mano por caso.** Es la única métrica de este lote que se puede instanciar con esfuerzo de anotación realista y sin gold standard exhaustivo.
2. La formalización coherencia/cobertura de Shahaf como **función objetivo** (no como validación).
3. La estructura multi-hilo de metro maps como representación de un conflicto con varias líneas.
4. La idea de DTELS de granularidad como parámetro explícito — evita la pelea inútil "¿esto es un evento o una etapa?".

**No aprovechable:**
- ROUGE y sus variantes: mide solape textual con resúmenes de referencia que aquí no existen y cuya construcción para 15 años de conflicto no es viable.
- Los benchmarks existentes: ninguno en español, ninguno con horizonte de década, todos con temas de crisis aguda.
- LLM-as-a-judge como *única* validación: es circular si el mismo tipo de modelo extrajo los atributos. Sirve como triaje, no como evidencia.

---

## 4. Dynamic Topic Models y modelado temático temporal

### 4.1 Las familias

1. **DTM (Blei & Lafferty 2006)** y **DETM (Dieng, Ruiz & Blei)**, embedded topic models dinámicos. `[MEM]` — no verifiqué estas dos referencias esta sesión; son de conocimiento estándar, pero conviene confirmar año/venue antes de citarlas.
2. **RollingLDA (Rieger, Lange, et al.)** — algoritmo de actualización de LDA para construir **series de tiempo consistentes** desde texto `[VERIF]` (paquete R `rollinglda`, https://github.com/JonasRieger/rollinglda y CRAN; ver también "Dynamic change detection in topics based on rolling LDAs", Rieger & Lange). No entrena un LDA sobre todos los chunks temporales a la vez: arranca con los primeros *w* chunks y modela los restantes condicionando en los últimos *m* `[VERIF]`.
   - **Motivación explícita: reducir la arbitrariedad del LDA clásico, cuyos resultados cambian erráticamente entre corridas** `[VERIF]`. Este es un argumento de *reproducibilidad*, no de ajuste — y es el argumento más fuerte que produjo esta literatura.
   - Aplicación de referencia: el Uncertainty Perception Indicator, medición de **narrativas económicas en evolución** `[VERIF]`.
   - **Limitaciones reconocidas:** número de tópicos fijo; sirve para monitorear evolución de largo plazo, **no para detectar señales débiles**; la interpretabilidad de los cambios se limita a comparar keywords `[VERIF]`.
   - Ecosistema: **`ttta` — Tools for Temporal Text Analysis** (arXiv:2503.02625) `[VERIF]`, librería que consolida esta línea.
3. **BERTopic temporal (Grootendorst 2022)** `[VERIF]` (arXiv:2203.05794). Mecánica: **primero se construye una representación global de tópicos ignorando el tiempo, y solo después se estiman post-hoc las importancias tópico-término sobre time slices predefinidos** `[VERIF]`.
   - **Consecuencia dura, y la más relevante de esta sección: en BERTopic dinámico los tópicos NO evolucionan; solo evoluciona su representación léxica.** La partición de documentos es atemporal por construcción. Un tópico no puede nacer, dividirse ni morir.
   - Segunda limitación documentada: al ser un modelo de clustering, **cada documento recibe una sola etiqueta de tópico**, lo que lo hace impracticable cuando se espera que los documentos contengan varios tópicos `[VERIF]`. Una nota que cubre a la vez el fallo judicial, la protesta y el anuncio de inversión es exactamente ese caso.
4. **BERTrend** (arXiv:2411.05930) `[VERIF]`: topic modeling neuronal orientado a **detección de tendencias emergentes**, que ataca precisamente el hueco de "señales débiles" que RollingLDA declara no cubrir.
5. **Híbrido DTM+LLM:** *Narrative Shift Detection: A Hybrid Approach of Dynamic Topic Models and Large Language Models* (2025) `[VERIF]` (arXiv:2506.20269). Es el trabajo más cercano en espíritu a "usar el modelo temático para localizar el cambio y el LLM para interpretarlo". `[DUDA]` — no verifiqué su protocolo de evaluación.
6. Aplicaciones de archivo histórico: *Automating Historical Insight Extraction from Large-Scale Newspaper Archives via Neural Topic Modeling* `[VERIF]` (arXiv:2512.11635, referencia recuperada; contenido no verificado). *Context is Key(NMF): Modelling Topical Information Dynamics in Chinese Diaspora Media* `[VERIF]` (arXiv:2410.12791).

### 4.2 Cómo se evalúa — y por qué esa evaluación está en crisis

- Métricas heredadas: **perplexity** (desacreditada: Chang et al., "Reading Tea Leaves", NIPS 2009, mostró que correlaciona negativamente con la interpretabilidad humana `[MEM]`), y **coherencia** (NPMI, C_v, UMass).
- **El hallazgo más consecuente de 2024–2026 en esta área es sobre fiabilidad, no sobre calidad.** Schroeder & Wood-Doughty (Northwestern), *Reliability of Topic Modeling*, arXiv:2410.23186 `[VERIF]`:
  - Argumentan que **la práctica estándar para cuantificar la fiabilidad de los topic models no captura aspectos esenciales de la variación**, y que los investigadores tratan indebidamente los tópicos aprendidos como si fueran ground truth `[VERIF]`.
  - Evalúan tres alternativas: coeficiente alfa estratificado, omega multivariante y fiabilidad maximal; concluyen que **el ω de McDonald es el que mejor encapsula la fiabilidad** `[VERIF]`.
  - **La práctica estándar (umbral de similitud coseno de 0,7 sobre top-words) sobreestima sistemáticamente la fiabilidad de LDA y subestima la de STM** `[VERIF]`.
  - **LDA obtiene calificaciones de fiabilidad "pobre" o "cuestionable" — 0,567 con 100 tópicos** `[VERIF]`, es decir, variación sustancial entre inicializaciones aleatorias que socava cualquier análisis downstream.
  - **Implicación directa y accionable: sin gold standard, la fiabilidad entre corridas (test-retest sobre semillas y sobre submuestras) es la evaluación disponible más defendible — y es una evaluación que este corpus sí puede hacer.**
- Comparativas experimentales recientes: *Experimental Evaluation of Dynamic Topic Modeling Algorithms* (Onah, arXiv:2508.00710) `[VERIF]` — verifiqué que el trabajo existe y su objeto; **no pude extraer sus algoritmos, datasets, métricas ni conclusiones** (PDF no parseable). No cito resultados.

### 4.3 Limitaciones para el caso de uso

- **Con ~3.700 documentos repartidos en 26 años, cualquier slice anual tiene ~140 documentos.** Es un régimen donde LDA es inestable y donde la coherencia estimada sobre el propio corpus es ruidosa. El resultado de Schroeder & Wood-Doughty aplica con más fuerza, no con menos.
- **Ninguna de estas familias modela actores.** Un tópico es una distribución de palabras; un conflicto es una relación entre partes. La brecha no es de ajuste, es de ontología.
- **Ninguna modela reactivación tras silencio.** Un tópico que desaparece 4 años y vuelve es, para DTM, o bien continuidad trivial (los pesos siguen ahí) o bien nada.
- Coherencia y perplexity **no responden la pregunta sustantiva** ("¿este modelo reconstruye el proceso?"). Son diagnósticos de ajuste, no de validez.

**Aprovechable:** el argumento de consistencia de series temporales de RollingLDA; el marco de fiabilidad de Schroeder & Wood-Doughty como protocolo de evaluación sin gold standard; BERTrend para el problema de señal débil. **No aprovechable:** BERTopic dinámico como modelo de evolución (no lo es); perplexity; comparar valores de coherencia contra los de la literatura (no son comparables entre corpus).

---

## 5. Multi-document event linking, Event Coreference y Entity Resolution

### 5.1 La tarea y su unidad

Event coreference resuelve si dos **menciones de evento** (típicamente un predicado con sus argumentos) refieren al mismo evento del mundo. Se divide en *within-document* (WD) y *cross-document* (CD). Es la tarea que, en principio, permitiría decir "esta nota de 2013 y esta de 2019 hablan del mismo hito".

### 5.2 Cómo se evalúa

- **Corpus canónico: ECB+** (extensión del EventCorefBank) `[VERIF]` (uso ubicuo en toda la literatura 2021–2026 recuperada).
- **Métricas: MUC, B³, CEAF-e, BLANC, LEA, y el promedio CoNLL F1** `[VERIF]` (CoNLL F1 es la métrica reportada en todos los trabajos recuperados).
- **Protocolo con un sesgo grave y bien documentado:** en la práctica se agrupan los documentos en *golden topics* y se evalúa la correferencia dentro de cada tópico por separado, **porque ECB+ no contiene enlaces de correferencia cross-topic** `[VERIF]`. Es decir: el benchmark regala la parte difícil (¿de qué caso habla este documento?) y evalúa solo la parte fácil.

### 5.3 Qué fracasó y por qué — el hallazgo más importante de esta sección

- **Bugert, Reimers & Gurevych, "Generalizing Cross-Document Event Coreference Resolution Across Multiple Corpora", *Computational Linguistics* 47(3):575, 2021** `[VERIF]` (https://direct.mit.edu/coli/article/47/3/575/102774). Muestra que el rendimiento **no generaliza entre corpus**: los sistemas entrenados en ECB+ caen fuera de él.
- **El rendimiento en ECB+ proviene mayoritariamente de una feature de solape de lemas.** Añadir discurso, correferencia de entidades y desambiguación de sentidos mejora BLANC F1 en solo ~1 punto porcentual; el preclustering de documentos aporta ~3 puntos de CoNLL F1 `[VERIF]` (cifras recuperadas de la literatura de 2023–2024 que cita este resultado; atribuyo el hallazgo a la línea Bugert et al. / Upadhyay et al. — **no verifiqué la autoría exacta de cada cifra**, ver §Lo que NO pude verificar).
- Consecuencia: **un baseline de lema es competitivo con el estado del arte.** Toda la sofisticación arquitectónica de la última década en CDEC compra muy poco sobre una heurística léxica.
- Estado 2024–2026: LLMs colaborativos (*Synergetic Event Understanding*, arXiv:2406.02148) `[VERIF]`; aumentación contrafactual centrada en racionales (arXiv:2404.01921) `[VERIF]`; racionales generados (NAACL 2024, https://aclanthology.org/2024.naacl-long.218.pdf) `[VERIF]`; multimodal con transferencia semántica lineal (LREC-COLING 2024, https://aclanthology.org/2024.lrec-main.1039/) `[VERIF]`, que reporta un techo de ensamble de **91,9 CoNLL F1** en ECB+ bajo supuestos de preprocesamiento `[VERIF]`. Las mejoras típicas del periodo son de 1,5–3,5 puntos CoNLL F1 sobre baselines `[VERIF]`.

### 5.4 Limitaciones para el caso de uso

- **ECB+ es inglés.** No verifiqué ningún corpus de event coreference en español con adopción comparable.
- **ECB+ no tiene distancia temporal.** Las menciones correferentes están a días de distancia, no a años. El fenómeno lingüístico de referirse en 2021 a un hecho de 2011 (mediante paráfrasis, elipsis, nombres que cambiaron) no está representado en ningún benchmark que haya verificado.
- **La ganancia del preclustering (~3 pts) se obtiene *dando* los tópicos.** En el caso real el preclustering *es* el problema, y ya está resuelto por otra vía (la columna de proyecto al 79,7%).
- Con solape de lemas siendo tan fuerte, y con nombres propios de proyecto muy distintivos en español ("Dominga", "Alto Maipo"), **una heurística de entidad+lema probablemente alcance la mayor parte del rendimiento disponible.** El estado del arte no ofrece un salto que justifique el coste.

**Entity resolution:** la literatura clásica (Fellegi-Sunter; blocking; luego deep ER tipo DeepMatcher/Ditto) evalúa sobre benchmarks de bases de datos estructuradas (productos, citas bibliográficas) con pares etiquetados y métricas P/R/F1 `[MEM]`. Su transferencia al problema de **normalizar nombres de actores en prensa** (una empresa que cambia de nombre, una comunidad que se nombra de cinco formas) es directa en técnica pero carece por completo de benchmark en el dominio.

---

## 6. Narrativa computacional y análisis de secuencias en sociología

Esta es la única de las seis literaturas cuya **unidad de análisis coincide** con el objeto (procesos largos, actores, secuencia, causalidad). Y es la que **no tiene evaluación automática**. Esa asimetría es el hecho central del lote.

### 6.1 Franzosi — Quantitative Narrative Analysis (QNA) y story grammars

- Roberto Franzosi, *From Words to Numbers: Narrative, Data, and Social Science* (2004) y *Quantitative Narrative Analysis* (Sage, 2010) `[VERIF]` (Sage Research Methods, https://methods.sagepub.com/book/quantitative-narrative-analysis; el año exacto de la edición Sage: `[DUDA]`, la búsqueda devolvió 2007 y 2010 según fuente).
- **Unidad de análisis: la cláusula semántica SVO — Sujeto-Verbo-Objeto**, donde los sujetos son típicamente actores sociales, los verbos acciones, y los objetos tanto actores como objetos físicos y abstractos `[VERIF]`. Implementada en un sistema de base de datos relacional, la story grammar permite recolectar información narrativa de miles de narrativas, y el análisis comparativo se hace con herramientas de redes y SIG `[VERIF]`.
- **Dominio de aplicación: narrativas de conflicto — huelgas, motines, eventos violentos — en investigación socio-histórica** `[VERIF]`. Es literalmente el dominio del corpus.
- **Cómo se valida:** no hay métrica. La validación es (a) fidelidad al texto fuente en la codificación, (b) acuerdo inter-codificador, (c) plausibilidad histórica del resultado. **El coste de codificación es el cuello de botella y la razón de que el método casi no se use** — el propio Franzosi enseña QNA en talleres presenciales `[VERIF]` (cursos NCRM, BGSS Humboldt, Bilgi).
- Automatización: Sudhahar, Franzosi et al., *Automating Quantitative Narrative Analysis of News Data*, JMLR W&CP vol. 17 (2011) `[VERIF]` (http://proceedings.mlr.press/v17/sudhahar11a/sudhahar11a.pdf). **Este es el precedente directo de "usar NLP para poblar una story grammar", y tiene 15 años.** Un LLM extractor de actor-demandante / actor-demandado / tipo de acción es, formalmente, una story grammar de Franzosi poblada automáticamente.

### 6.2 Bearman & Stovel — narrative networks

- Bearman & Stovel, *Becoming a Nazi: A model for narrative networks*, **Poetics 27 (2000): 69–90** `[VERIF]` (ScienceDirect S0304422X99000224; PDF en core.ac.uk).
- **Representan narrativas como redes: los elementos de la secuencia narrativa son nodos y las cláusulas narrativas son arcos**, lo que permite observar y medir rasgos estructurales nuevos de la narrativa `[VERIF]`.
- Corpus: relatos autobiográficos de convertirse en nazi `[VERIF]`. N muy pequeño, codificación manual.
- **Aporte transferible:** la idea de que una narrativa tiene *estructura medible* (densidad, centralidad de un evento, existencia de puntos de no retorno / cuellos de botella estructurales). Un conflicto de 12 años puede caracterizarse por métricas de red sobre su grafo de eventos sin necesitar gold standard — **son estadísticos descriptivos, no predicciones que requieran validación contra una verdad**.
- **Limitación:** ninguna evaluación automática, ninguna prueba de que la red extraída sea "la correcta". La crítica estándar es que la construcción del grafo ya contiene la interpretación.

### 6.3 Griffin — Event-Structure Analysis (ESA)

- Griffin, *Narrative, Event-Structure Analysis, and Causal Interpretation in Historical Sociology*, **American Journal of Sociology 98(5), 1993** `[VERIF]` (https://www.journals.uchicago.edu/doi/abs/10.1086/230140). También Griffin, *Temporality, Events, and Explanation in Historical Sociology*, Sociological Methods & Research 20(4), 1992 `[VERIF]`; y *Historical Sociology, Narrative and Event-Structure Analysis: Fifteen Years Later*, Sociologica, 2007 `[VERIF]` (rivisteweb doi 10.2383/25956).
- **Procedimiento:** "desempaquetar" un evento en partes constituyentes y reconstituirlo analíticamente como interpretación causal de qué pasó y por qué, explotando la *narratividad* del evento — su orden temporal, conectividad y despliegue — para inferir vínculos causales entre acciones, identificar contingencias y seguir sus consecuencias `[VERIF]`.
- Caso: un linchamiento en Mississippi en 1930; el argumento es que ESA permite construir interpretaciones causales **replicables y generalizables** `[VERIF]`.
- **Por qué fracasó en adopción — hallazgo directamente relevante:** la escasa recepción de ESA se atribuye a sus **exigencias intelectuales y a la necesidad de conocimiento profundo del caso específico**, lo que la hace poco atractiva frente a metodologías más fáciles; y su foco histórico y ausencia de análisis numérico aleja a los investigadores positivistas y generalizadores `[VERIF]`.
  - Esto es un diagnóstico de economía de la investigación, no de validez del método. **La pregunta de diseño que abre: ¿puede un LLM absorber el coste de conocimiento-de-caso que hundió a ESA?** Es la apuesta implícita de cualquier pipeline moderno sobre este material.

### 6.4 Abbott — sequence analysis y optimal matching

- Abbott & Forrest (1986) introducen el análisis de secuencias en ciencias sociales; Abbott importa **optimal matching (OMA)**, técnica que detecta similitudes entre secuencias `[VERIF]` (Wikipedia "Sequence analysis in social sciences", Oxford Bibliographies "Sequence Analysis").
- **Abbott & Tsay, "Sequence Analysis and Optimal Matching Methods in Sociology: Review and Prospect", Sociological Methods & Research 29(1), 2000** `[VERIF]` (https://journals.sagepub.com/doi/10.1177/0049124100029001001), con la réplica crítica de **Lawrence L. Wu en el mismo número** `[VERIF]` (10.1177/0049124100029001003).
- **Unidad de análisis: la secuencia completa como objeto holístico** — una sucesión de estados. Es exactamente la unidad "trayectoria del conflicto".
- **Cómo se valida — y aquí está lo aprovechable:**
  - La cuestión de la "validación" en Abbott & Tsay es si las distancias intra-cluster son significativamente menores que las inter-cluster `[VERIF]`.
  - Simulaciones muestran que **las inferencias sobre el número de grupos o la pertenencia exacta a clusters deben hacerse con cautela**, y se señala la necesidad de herramientas de validación adecuadas `[VERIF]`.
  - **Validación por bootstrap paramétrico de tipologías de secuencias** `[VERIF]` (https://pmc.ncbi.nlm.nih.gov/articles/PMC8314995/). **Esta es, de toda la revisión, la técnica de validación sin gold standard más directamente instanciable:** se compara la estructura de clusters obtenida contra la que produciría un modelo nulo que preserva propiedades marginales de las secuencias. Si la tipología de trayectorias de conflicto no supera al nulo, no hay tipología.
  - Panorama actual: *Sequence Analysis: Where Are We, Where Are We Going?* en Ritschard & Studer (eds.), Springer 2018 `[VERIF]` (10.1007/978-3-319-95420-2_1). Ecosistema `TraMineR` en R `[MEM]`.
- **Limitación crítica para el caso:** OMA requiere secuencias **sobre un alfabeto de estados común y con eje temporal alineado**. Definir el alfabeto (¿qué estados puede ocupar un conflicto?) es un acto teórico previo, no un resultado del método. Y con 5 casos, N=5 secuencias: OMA no tiene nada que clusterizar. **Sequence analysis aporta el lenguaje conceptual, no el aparato inferencial, a esta escala.**

### 6.5 El puente 2023–2026: narrativa computacional con LLMs

- **Keith Norambuena, Mitra & North, *A Survey on Event-based News Narrative Extraction*, ACM Computing Surveys** `[VERIF]` (arXiv:2302.08351; abstract verificado). **Screening de más de 900 artículos, de los que 54 resultaron relevantes; se sintetizan y organizan por modelo de representación, criterios de extracción y enfoques de evaluación** `[VERIF]`. **Este es el punto de entrada obligado del lote** — es el único trabajo que trata explícitamente la evaluación como eje de organización de la literatura.
  - Nota: Brian Keith Norambuena es investigador en Chile (Universidad Católica del Norte) `[MEM]` — relevante para contexto de colaboración y para la posibilidad de que exista trabajo en español.
- **Narrative Maps** (Keith Norambuena, Mitra & North): modelo computacional de representación visual que permite al analista ver el panorama general de una narrativa, descubrir relaciones nuevas entre eventos y modelar la conexión entre líneas argumentales `[VERIF]`. *Design guidelines for narrative maps in sensemaking tasks*, **Information Visualization, 2022** `[VERIF]` (10.1177/14738716221079593). Herramienta: **NMVT (Narrative Maps Visualization Tool)**, SoftwareX 2025 `[VERIF]` (S2352711025003437).
  - **Evaluación por proxy de constructo:** *Evaluating the Ability of Computationally Extracted Narrative Maps to Encode Media Framing* (Concha Macías & Keith Norambuena, Text2Story@ECIR 2024) `[VERIF]` (arXiv:2405.02677). **Estrategia clave: en vez de comparar contra un gold standard de narrativa, se pregunta si la estructura extraída codifica una variable sociológica independientemente medible (el encuadre mediático).** Es un patrón de validación replicable con variables como actor, tipo de acción o resultado regulatorio.
  - *Explainable AI Components for Narrative Map Extraction* (German, Keith et al., 2025) `[VERIF]` (arXiv:2503.16554).
- **Extracting narrative signals from public discourse: a network-based approach** (2024) `[VERIF]` (arXiv:2411.00702): usa el **modelo actancial de Greimas** — seis roles funcionales de personaje, agnósticos al género y por tanto altamente generalizables — para representar narrativas, con la ambición de rastrear narrativas a través de artículos, comentarios, redes y discursos políticos `[VERIF]`. **Es una story grammar de Franzosi con vocabulario estructuralista y extracción automática.**
- **LLM-as-a-judge como sustituto de gold standard:** *LLM-as-a-Judge Approaches as Proxies for Mathematical Coherence in Narrative Extraction*, Electronics 14(13):2735, 2025 `[VERIF]` (doi:10.3390/electronics14132735). **Reportan correlaciones de Pearson de hasta 0,65 con la coherencia matemática, con fiabilidad inter-evaluador alta (ICC > 0,92), sobre artículos de prensa acerca de protestas en Cuba y sobre artículos científicos** `[VERIF]`.
  - Lectura honesta de esa cifra: **r ≈ 0,65 es una correlación moderada.** Un ICC alto entre jueces LLM mide consistencia entre modelos, **no acuerdo con humanos ni con la realidad**. Es evidencia de que el proxy es estable, no de que sea válido. Además el caso de estudio (protestas en Cuba) es hispanohablante, lo que sí es un antecedente útil.
- *Mapping News Narratives Using LLMs and Narrative-Structured Text Embeddings*, ACM Web Science 2025 `[VERIF]` (10.1145/3717867.3717868). *Interactive Narrative Analytics: Bridging Computational Narrative Extraction and Human Sensemaking* (arXiv:2601.11459) `[VERIF]` — la línea 2026 apunta a **el humano en el bucle como método de validación, no como parche**.
- Precisión reportada en una línea de extracción automática de rasgos narrativos: **85,6%**, con la advertencia explícita de los autores de que las representaciones extraídas **no pretenden ser anotaciones gold-standard exhaustivas sino un proxy fiable y escalable para análisis descriptivo a gran escala** `[VERIF]` (recuperado de la búsqueda; **no verifiqué de qué paper concreto proviene esta cifra** — ver §Lo que NO pude verificar). Esa formulación — *proxy para análisis descriptivo, no gold standard* — es el encuadre epistemológico más defendible que produjo esta literatura.

---

## 7. Síntesis transversal: el problema de la evaluación sin gold standard

Lo que la literatura ofrece realmente, ordenado por coste y por fuerza probatoria:

| Estrategia | Origen verificado | Coste | Qué prueba | Qué NO prueba |
|---|---|---|---|---|
| **Fiabilidad test-retest** (ω de McDonald sobre semillas/submuestras) | Schroeder & Wood-Doughty 2024 `[VERIF]` | bajo | que el resultado no es artefacto de inicialización | que el resultado sea correcto |
| **Bootstrap paramétrico contra modelo nulo** | validación de tipologías en sequence analysis `[VERIF]` | bajo-medio | que la estructura excede el azar | que la estructura sea la sociológicamente pertinente |
| **Date-selection F1 contra hitos anotados a mano** | TLS `[VERIF]` | medio (10–20 hitos por caso) | que el sistema encuentra los mismos momentos que un experto | cobertura, ni interpretación |
| **Validación por constructo externo** (¿la estructura codifica una variable independiente?) | Concha Macías & Keith 2024 `[VERIF]` | medio | validez convergente | corrección estructural |
| **Acuerdo inter-codificador humano sobre muestra** | Franzosi, tradición QNA `[VERIF]` | alto | validez de la codificación | escalabilidad |
| **LLM-as-a-judge** | Electronics 2025, r≈0,65 `[VERIF]` | bajo | consistencia | validez; y es circular si el mismo tipo de modelo generó los datos |
| **Miss / false-alarm normalizado por prior** | TDT `[VERIF]` | alto (requiere anotación exhaustiva) | rendimiento de detección | nada sin gold standard |

**Observación de fondo:** ninguna literatura del lote evalúa "reconstrucción de un proceso social de 10 años". Las métricas existen para eventos (días), historias (semanas) o tópicos (distribuciones de palabras). **El objeto "proceso" no tiene métrica.** Cualquier trabajo que la construya está haciendo contribución metodológica, no aplicación.

---

## 8. Lo que NO pude verificar

Enumero explícitamente para que nada de esto se cite como establecido:

1. **Las cifras exactas del techo de rendimiento en Allan, Lavrenko & Jin, CIKM 2000.** El PDF de CIIR no fue parseable. Verifiqué autoría, título, venue, año y páginas; **no verifiqué ninguna cifra**.
2. **El tamaño de corpus, los idiomas y las métricas exactas de DTELS** (arXiv:2411.09297). PDF no parseable. Verifiqué existencia, título, año y las dimensiones de evaluación en términos generales.
3. **Algoritmos, datasets, métricas y conclusiones de *Experimental Evaluation of Dynamic Topic Modeling Algorithms*** (arXiv:2508.00710). PDF no parseable.
4. **La atribución exacta de las cifras de event coreference** (lema como fuente principal del rendimiento; +1 pt BLANC por features adicionales; +3 pts CoNLL por preclustering). El hallazgo es sólido y consensuado en la literatura recuperada, pero **no confirmé qué paper reporta cada número**. Antes de citar, ir a Bugert, Reimers & Gurevych (Computational Linguistics 47(3), 2021) directamente.
5. **La procedencia de la cifra de 85,6% de precisión en extracción de rasgos narrativos.** Apareció en resultados de búsqueda sin atribución clara a un paper concreto.
6. **Blei & Lafferty (DTM, 2006) y Dieng, Ruiz & Blei (DETM).** No verificados esta sesión; marcados `[MEM]`.
7. **Chang et al., "Reading Tea Leaves" (NIPS 2009).** No verificado esta sesión; marcado `[MEM]`.
8. **Timeline17 y Crisis** como benchmarks de TLS: `[MEM]`, no verificados.
9. **Variante exacta de F1 de clustering usada por Miranda et al. 2018**, y confirmación directa de las cifras del dataset (33.807 / 20.803 / 13.004) contra el paper original y no contra literatura derivada.
10. **La afiliación chilena de Brian Keith Norambuena** y, más importante, si existe algún corpus, benchmark o gold standard de detección de eventos, storylines o narrativa **en español**. No encontré ninguno más allá del componente español del dataset de Miranda et al. 2018. **Esta ausencia es un hallazgo, pero no puedo afirmarla como exhaustiva.** Hice una pasada sobre IberLEF/SEPLN (campaña de evaluación en español y lenguas ibéricas, organizada desde 2019 en el marco del congreso de la SEPLN `[VERIF]`, http://www.sepln.org/iberlef/workshop): **no encontré ninguna tarea compartida de detección de eventos en noticias, storyline detection, timeline summarization ni event coreference en español.** Lo más próximo verificado es **DA-VINCIS @ IberLEF 2023 — Detection of Aggressive and Violent Incidents from Social Media in Spanish** `[VERIF]` (hispadoc, cód. 9093260), que es clasificación de incidentes en redes sociales, no reconstrucción temporal. **No revisé exhaustivamente todas las ediciones 2019–2026**, por lo que la afirmación queda como "no encontrado", no como "no existe".
11. **El año exacto de la edición Sage de *Quantitative Narrative Analysis* de Franzosi** (2007 vs. 2010).
12. **El protocolo de evaluación de *Narrative Shift Detection*** (arXiv:2506.20269) y de *TimelineReasoner* (arXiv:2605.12518): solo verifiqué existencia y título.

---

## 9. Vacíos reales de la literatura

Distingo "vacío real" (nadie lo ha hecho) de "no lo encontré" (ver §8).

1. **No existe métrica ni benchmark para reconstrucción de procesos de década.** Todas las métricas verificadas operan en escalas de días a meses. El objeto de escala decenal cae entre TLS (demasiado corto, demasiado resumen) y DTM (demasiado agregado, sin actores). Este es el vacío principal y es genuino.
2. **No existe benchmark de event coreference con distancia temporal larga.** ECB+ tiene menciones a días de distancia. El fenómeno de la referencia diferida a años de distancia — con cambios de nombre, elipsis, y reencuadre retrospectivo — no está representado en ningún recurso que haya verificado. Es un vacío nombrable y publicable.
3. **La reactivación tras silencio no está modelada por ninguna familia.** TDT cierra tópicos; el clustering de streams cierra clusters por ventana; DTM asume continuidad suave; TLS asume un periodo acotado. Un conflicto que duerme 4 años y vuelve rompe los cuatro supuestos.
4. **Divorcio total entre la unidad "actor" y la unidad "tópico".** Las literaturas que tienen actores (Franzosi, Bearman & Stovel, Greimas/actancial) no tienen evaluación automática; las que tienen evaluación automática no tienen actores. Nadie ha construido una métrica de calidad de reconstrucción que sea sensible a *quién* hace qué a quién.
5. **La evaluación de narrativa está migrando a LLM-as-a-judge sin haber resuelto su circularidad.** La mejor cifra que verifiqué es r ≈ 0,65 contra una métrica matemática (no contra humanos). Nadie ha establecido, en la literatura que revisé, la validez de LLM-as-a-judge para narrativa contra juicio experto de dominio.
6. **Ausencia aparente de recursos en español** para todas estas tareas salvo el componente español de Miranda et al. 2018. Diez años de IberLEF no han producido una tarea compartida de detección de eventos, storylines o timelines en noticias en español (verificado como "no encontrado", §8.10). Dado que existen tareas de sentimiento, lenguaje ofensivo, resumen y detección de incidentes violentos, la ausencia sugiere que la comunidad hispanohablante de PLN no ha tratado la temporalidad de eventos noticiosos como problema evaluable. **Es un vacío que un trabajo sobre prensa chilena puede ocupar.**
7. **El régimen de "miles, no millones" está desatendido.** La literatura de event detection optimiza para escala masiva; la de sociología narrativa opera con decenas de casos codificados a mano. El rango de 10^3–10^4 documentos —donde un LLM puede leer todo el corpus y un humano puede auditar una muestra sustancial— es precisamente donde ninguna de las dos tradiciones diseñó sus métodos.
8. **Nadie ha resuelto la granularidad.** DTELS lo convierte en parámetro (avance), pero no da criterio para elegirlo. La pregunta "¿esto es un evento, un episodio o una etapa del conflicto?" sigue siendo una decisión teórica sin apoyo empírico en toda la literatura revisada.
9. **Griffin diagnosticó hace 20 años el obstáculo que sigue vigente:** ESA no se adoptó por el coste de conocimiento profundo del caso. Ninguna literatura verificada ha probado que la automatización reduzca ese coste sin destruir lo que hacía valioso al método.

---

*Fin del documento. Compilado con ~16 búsquedas web y 6 fetches; búsquedas limitadas por presupuesto. Priorizó cobertura de las seis áreas sobre exhaustividad dentro de cada una.*

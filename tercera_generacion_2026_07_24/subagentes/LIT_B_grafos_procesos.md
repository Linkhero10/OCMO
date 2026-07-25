# LIT_B — Estado del arte: grafos temporales, minería de procesos y métodos temporales

**Fecha:** 2026-07-24
**Alcance:** revisión bibliográfica verificable. No contiene propuestas de arquitectura, ni crítica de sistemas locales, ni diseño ontológico.
**Convención de citas:**
- `[VERIF]` = verificada en la web en esta sesión (URL, venue o DOI consignado).
- `[VERIF-snip]` = la existencia del trabajo está verificada por URL, pero el dato numérico o afirmación concreta proviene de un fragmento de resultado de búsqueda y **no** de la lectura del texto completo.
- `[MEM]` = recordada, no verificada esta sesión.
- `[DUDA]` = plausible pero incierta; tratar como pista, no como cita.

---

## 0. Cómo leer este informe

El problema de referencia (reconstruir procesos socioambientales de 5–15 años a partir de ~3.7k noticias en español, sin gold standard de procesos) tiene una propiedad que atraviesa los ocho temas: **la unidad de análisis "proceso" o "caso" no está dada por los datos**. Casi toda la literatura de este lote presupone que sí lo está —o que es irrelevante— y las que no lo presuponen son un nicho pequeño y poco maduro. He organizado cada sección alrededor de esa pregunta.

---

## 1. Temporal Knowledge Graphs (TKG)

### 1.1 Representación y unidad de análisis

La unidad canónica de un TKG es la **cuádrupla** `(sujeto, relación, objeto, t)` o la quíntupla con intervalo `(s, r, o, t_inicio, t_fin)`. El tiempo indica la **validez** del hecho, en timestamp puntual o en intervalo `[VERIF-snip]` (formulación estándar recogida en varias fuentes; ver survey abajo).

- **Survey de TKG completion:** "Temporal Knowledge Graph Completion: A Survey", IJCAI 2023 `[VERIF]` (https://www.ijcai.org/proceedings/2023/0734.pdf).
- **Survey de TKGC con taxonomía:** "A Survey on Temporal Knowledge Graph Completion: Taxonomy, Progress, and Prospects", arXiv:2308.02457 `[VERIF]`.
- **Survey de embeddings temporales:** "A survey on temporal knowledge graph embedding: Models and applications", *Knowledge-Based Systems* (Elsevier) `[VERIF]` (ScienceDirect S0950705124010888; año ≈2024 `[DUDA]`).
- **Modelos de representación temporal clásicos:**
  - **HyTE** — asocia cada timestamp a un hiperplano y proyecta entidades/relaciones sobre él `[VERIF-snip]`; EMNLP 2018 `[MEM]`.
  - **TA-DistMult / TA-TransE** — codifica el token temporal como secuencia con LSTM `[MEM]`.
  - **TNTComplEx** — descomposición tensorial compleja con penalización de suavidad temporal para que timestamps vecinos aprendan representaciones parecidas `[VERIF-snip]`; ICLR 2020 `[MEM]`.
  - **TuckERT** — descomposición Tucker 4-way `[VERIF-snip]`.
  - Limitación reportada explícitamente: HyTE y variantes "ignoran la diversidad de propiedades temporales potenciales y la dependencia temporal entre hiperplanos vecinos"; y la mayoría de modelos dependen enteramente de interacciones de vecindario histórico, lo que dificulta capturar propiedades semánticas globales dependientes de la consulta `[VERIF-snip]`.

**Punto crítico para el problema de referencia:** el intervalo de validez en TKG es *del hecho*, no *del proceso*. Un TKG puede decir "empresa X tiene permiso ambiental Y entre 2013 y 2019"; no tiene primitiva para "este conjunto de hechos pertenece al mismo conflicto". La agrupación en procesos es exógena al formalismo.

### 1.2 Construcción de TKG desde texto

- **"Event-Centric Temporal Knowledge Graph Construction: A Survey"**, *Mathematics* (MDPI) 11(23):4852, 2023 `[VERIF]` (https://www.mdpi.com/2227-7390/11/23/4852 — URL verificada; el servidor devolvió 403 al intento de lectura completa, así que el contenido detallado queda `[MEM]`: extracción de eventos, atributos, relaciones temporales, y construcción de grafos event-centric o timelines).
- **"A Comprehensive Survey on Automatic Knowledge Graph Construction"**, arXiv:2302.05019 `[VERIF]`.
- **"LLMs for Knowledge Graph Construction and Reasoning"**, arXiv:2305.13168 `[VERIF]`.
- **ATOM** — "AdapTive and OptiMized dynamic temporal knowledge graph construction using LLMs", Lairgi, Moncla, Benabdeslem, Cazabet, Cléau; Findings of EACL 2026, arXiv:2510.22590 `[VERIF]` (abstract leído). Estrategia few-shot: (1) descomponer documentos en **hechos atómicos mínimos**, (2) construir TKGs distinguiendo **tiempo de observación** vs **tiempo de validez**, (3) fusionar grafos en paralelo. Reporta ≈18% más exhaustividad, ≈33% mejor **estabilidad entre corridas**, y ≈90% menos latencia frente a baselines `[VERIF]`.
  - **Lo más aprovechable de todo el tema 1**: (a) la distinción explícita observación/validez —directamente relevante para prensa, donde la fecha del artículo ≠ la fecha del hecho—; y (b) el hecho de que *la inestabilidad entre corridas de extracción LLM se trata como métrica de primer orden*, no como detalle.
- **Zep** — "A temporal knowledge graph architecture for agent memory", 2025 `[VERIF-snip]`. Es memoria de agentes, no análisis de corpus; relevancia baja pero muestra que la invalidación temporal de hechos (edge invalidation) es hoy una práctica de ingeniería establecida `[DUDA]` sobre detalles.

### 1.3 TKG forecasting/completion y su evaluación — aquí está el hallazgo más severo

- **Gastinger et al., "Comparing Apples and Oranges? On the Evaluation of Methods for Temporal Knowledge Graph Forecasting"**, ECML PKDD 2023 `[VERIF]` (también versión NEC: https://neclab.eu/fileadmin/user_upload/On_the_Evaluation_of_Methods_for_Temporal_Knowledge_Graph_Forecasting.pdf). Documenta problemas de evaluación en la literatura de TKG forecasting, propone un protocolo unificado y re-evalúa el estado del arte. Distingue single-step, multi-step y single-step online (con actualización del modelo) y advierte que **los resultados de single-step no son comparables con multi-step**, algo que la literatura previa mezclaba. Datasets: GDELT, YAGO, WIKI, ICEWS14, ICEWS18. Métricas: MRR y Hits@k en *time-aware filtered setting* `[VERIF-snip]`.
- **"History Repeats Itself: A Baseline for Temporal Knowledge Graph Forecasting"**, IJCAI 2024 `[VERIF]` (https://www.ijcai.org/proceedings/2024/0444.pdf). Baseline de **recurrencia** (repetir historia reciente) competitivo con modelos neuronales complejos `[VERIF-snip]` sobre la tesis central; magnitudes exactas `[MEM]`.
- **Lee et al., "Temporal Knowledge Graph Forecasting Without Knowledge Using In-Context Learning"**, arXiv:2305.10613 `[VERIF]`; EMNLP 2023 `[MEM]`. LLM en in-context learning sobre historia de cuádruplas, compitiendo con modelos entrenados — indicio fuerte de que gran parte del desempeño reportado en ICEWS/GDELT es **memorización de patrones de repetición**, no razonamiento.
- **GenTKG**, Findings of NAACL 2024 `[VERIF]` (https://aclanthology.org/2024.findings-naacl.268.pdf).
- **CEGRL-TKGR** (framework de representación con enfoque causal), COLING 2025 `[VERIF-snip]`, `[DUDA]` en detalles.
- **DynaGen**, arXiv:2512.12669 `[VERIF]` (URL); contenido `[MEM]`.
- **RECIPE-TKG** (TKGC con LLM desde historia esparsa), arXiv:2505.17794 `[VERIF]` (URL).
- **zrLLM** (aprendizaje relacional zero-shot en TKG con LLMs), arXiv:2311.10112 `[VERIF]` (URL).

**Lo que fracasó / se relativizó:** la carrera de arquitecturas de TKG forecasting sobre ICEWS/GDELT quedó bajo sospecha metodológica por dos frentes simultáneos: protocolos no comparables (Gastinger et al.) y baselines triviales de recurrencia que igualan al estado del arte (IJCAI 2024). Esto no invalida los modelos, pero **invalida usar sus números publicados como evidencia de que "TKG forecasting funciona"**.

### 1.4 Limitaciones para el problema de referencia
- **Escala:** ICEWS14/18, GDELT, WIKI, YAGO tienen del orden de cientos de miles a millones de cuádruplas `[MEM]`. Un corpus de 3.742 noticias produce, incluso con extracción generosa, un TKG de tamaño que no soporta entrenamiento de estos modelos con validación limpia.
- **Horizonte 10+ años:** la evaluación estándar en TKG forecasting es **un paso o pocos pasos** sobre grillas temporales regulares (día/mes). No hay protocolo establecido para "predecir/reconstruir la trayectoria de un proceso de 12 años".
- **Español:** no encontré benchmarks de TKG en español. `[Vacío]`
- **Sin gold standard:** MRR/Hits@k requieren cuádruplas de referencia. Sin ellas, la única evaluación honesta es intrínseca (estabilidad, cobertura) o de caso (Dominga, Ventanas…) — exactamente el tipo de métrica que ATOM adopta (exhaustividad + estabilidad) `[VERIF]`.
- **Aprovechable:** el esquema cuádrupla/quíntupla con `tiempo_observación` vs `tiempo_validez`; la disciplina de medir estabilidad de extracción entre corridas; y la advertencia de que un baseline de repetición debe incluirse siempre.
- **No aprovechable:** entrenar TKG embeddings/forecasters; reportar MRR/Hits@k como si fuera evidencia externa.

---

## 2. Dynamic / Temporal Graph Neural Networks

### 2.1 Familia y unidad de análisis
La unidad es el **nodo** (entidad persistente) y el **evento de interacción** (arista con timestamp). La tarea dominante es **predicción dinámica de enlaces** (y, secundariamente, clasificación de nodos dinámica).

- **TGN** (Temporal Graph Networks, Rossi et al.) — memoria por nodo actualizada por mensajes de eventos; ICML 2020 workshop / arXiv 2020 `[MEM]`.
- **EvolveGCN** — RNN que evoluciona los *pesos* de la GCN entre snapshots; AAAI 2020 `[MEM]`.
- **DySAT** — self-attention estructural + temporal sobre snapshots; WSDM 2020 `[MEM]`.
- **JODIE, TGAT, CAWN, GraphMixer, DyGFormer** — familia posterior `[MEM]`.

### 2.2 Evaluación — el segundo hallazgo severo
- **Poursafaei et al., 2022** — "Towards Better Evaluation for Dynamic Link Prediction" `[MEM]` en el título exacto; NeurIPS 2022 Datasets & Benchmarks `[MEM]`. Contenido verificado por fuentes secundarias `[VERIF-snip]`: construyen seis datasets dinámicos nuevos (política, economía, transporte) e introducen **dos estrategias de muestreo negativo** más difíciles. Muestran que los benchmarks establecidos (Reddit, Wikipedia, MOOC, LastFM) tienen preprocesamiento inconsistente y negativos triviales, produciendo métricas infladas (>95% AP en Wikipedia/Reddit) y comparaciones no fiables `[VERIF-snip]`. Introducen además baselines de **repetición de aristas** que son fuertes.
- **Temporal Graph Benchmark (TGB)**, NeurIPS 2023 `[VERIF]` (https://cs.stanford.edu/people/jure/pubs/temporal-neurips23.pdf). Datasets grandes y estandarizados, métrica MRR con muchos negativos.
- **TGB-Seq**, arXiv:2502.02975 `[VERIF]`. Argumenta que los benchmarks temporales están dominados por dinámicas repetitivas y propone datasets con dinámica secuencial compleja donde las TGNN rinden mucho peor `[VERIF-snip]`.
- **"Temporal-Aware Evaluation and Learning for Temporal Graph Neural Networks"**, arXiv:2412.07273 `[VERIF]` (URL).
- **"Exploring Time Granularity on Temporal Graphs for Dynamic Link Prediction"**, arXiv:2311.12255 `[VERIF]` (URL). Relevante: la granularidad temporal elegida cambia los resultados `[VERIF-snip]` de la premisa.

### 2.3 Exigencias de datos y supervisión
- **Supervisión:** la predicción de enlaces es autosupervisada (las aristas observadas son las etiquetas), lo cual parece atractivo sin gold standard. **Pero** eso solo evalúa "¿ocurrirá esta interacción?", no "¿este conjunto de interacciones es un proceso?". No hay tarea de "descubrimiento de procesos" en esta literatura.
- **Volumen:** los datasets de TGB están en órdenes de millones de aristas `[MEM]`; los clásicos (Wikipedia, Reddit) en cientos de miles `[MEM]`. Con ~3.7k noticias, el grafo actor–actor–tiempo tendría a lo más miles de aristas y unos cientos de nodos recurrentes. Entrenar TGN/DySAT en ese régimen es posible mecánicamente pero **no evaluable**: la varianza entre semillas domina.
- **Horizonte largo:** las TGNN están diseñadas para el siguiente paso o próximos pasos. Nada en esta literatura aborda trayectorias de 10 años.

**Aprovechable:** la práctica de muestreo negativo difícil y el baseline de repetición como control obligatorio; el marco conceptual de "memoria por nodo" para actores que aparecen y desaparecen.
**No aprovechable:** entrenar una TGNN como método principal a este volumen; y sobre todo, no hay ninguna TGNN cuya salida sea un "proceso".

---

## 3. Causal graphs y descubrimiento causal en series de eventos sociales

- **PCMCI / PCMCI+** — Runge et al., "Detecting and quantifying causal associations in large nonlinear time series datasets", *Science Advances* 2019, DOI 10.1126/sciadv.aau4996 `[VERIF]`. PCMCI+ distingue explícitamente enlaces causales *lagged* y *contemporáneos* y admite tests de independencia no lineales `[VERIF-snip]`.
- **Survey:** "Causal Discovery from Temporal Data: An Overview and New Perspectives", *ACM Computing Surveys*, DOI 10.1145/3705297 `[VERIF]`.
- **Series irregulares:** "Causal Discovery on Irregular Time Series", arXiv:2607.18226 `[VERIF]` (URL). Existe justamente porque PCMCI/PCMCI+ **asumen muestreo regular** `[VERIF-snip]`.
- **No estacionariedad:** "SpaceTime: Causal Discovery from Non-Stationary Time Series", arXiv:2501.10235 `[VERIF]`; "CDANs", arXiv:2302.03246 `[VERIF]`.
- **Grafos causales resumen extendidos:** "Inferring extended summary causal graphs from observational time series", arXiv:2205.09422 `[VERIF]`.

### Qué es defendible y qué no
Verificado como limitaciones reconocidas en la literatura `[VERIF-snip]`:
- Granger puede dar resultados engañosos con **confundidores no observados**, no lineales, o no estacionariedad; captura solo relaciones predictivas e ignora efectos instantáneos y ruido dependiente de la historia.
- PCMCI/PCMCI+ **asumen observaciones regularmente muestreadas** y no son adecuados para sistemas muy deterministas.

Para el problema de referencia esto significa: una serie de eventos contenciosos extraída de prensa viola simultáneamente casi todos los supuestos —muestreo irregular, no estacionariedad estructural (cambios de ley, de gobierno), confundidores masivos no observados (agenda mediática, ciclo electoral), y **el propio proceso de medición es endógeno** (más conflicto → más cobertura → más eventos observados). No conozco trabajo que resuelva esto para datos de eventos de prensa. `[Vacío]`

**Defendible:** grafos causales como **objeto de anotación/hipótesis** (mapas causales cualitativos, process tracing), o análisis de precedencia temporal descriptiva.
**No defendible:** correr un algoritmo de descubrimiento causal sobre conteos de eventos extraídos de prensa y presentar las aristas como causalidad. Es el punto donde el sesgo de cobertura (§7) y el supuesto causal se multiplican.
**Nota:** "CEGRL-TKGR" y "Causal Knowledge Guided Societal Event Forecasting" (arXiv:2112.05695 `[VERIF]` URL) usan "causal" en sentido de regularización representacional, no de identificación causal. No confundir.

---

## 4. Process mining — el tema más directamente pertinente y el más mal ajustado

### 4.1 Presupuesto fundacional
Un event log requiere **case ID + actividad + timestamp** `[VERIF-snip]` (formulación estándar; ver Process Mining Manifesto, IEEE TF-PM, https://www.tf-pm.org/upload/1580737614108.pdf `[VERIF]`).
- **Alpha miner** — van der Aalst, Weijters, Maruster, *IEEE TKDE* 2004 `[MEM]`.
- **Inductive Miner** — Leemans, Fahland, van der Aalst, ~2013 `[MEM]`.
- **Conformance checking** — detección y cuantificación de inconsistencias entre modelo y log `[VERIF-snip]`; alignment-based, Adriansyah/van der Aalst `[MEM]`.

### 4.2 Qué pasa cuando no existe case ID — el núcleo del asunto
Verificado `[VERIF-snip]` con fuentes:
- El problema tiene nombre propio y es de larga data en la comunidad: **event-case correlation problem** / **case notion discovery problem**; los logs sin case ID se llaman **unlabeled event logs**.
- Ocurre cuando el sistema de origen no registra eventos de forma orientada a procesos.
- **Intentos tempranos** basados en modelos de Markov de primer orden y en **Correlation Miner** (programación cuadrática) son "muy limitados en presencia de loops" `[VERIF-snip]`. Es decir: **el enfoque clásico fracasó justamente en procesos cíclicos**, y los conflictos socioambientales son cíclicos por definición (evaluación → rechazo → recurso → reingreso).
- **Trabajos concretos:**
  - "Discovering Process Models from Unlabelled Event Logs" (Ferreira & Gillblad `[MEM]`), BPM 2009 `[DUDA]` — enfoque de Markov de primer orden `[VERIF-snip]` de la caracterización.
  - "Deducing Case IDs for Unlabeled Event Logs" `[VERIF]` (existencia; academia.edu).
  - **"Attribute-Driven Case Notion Discovery for Unlabeled Event Logs"**, Springer, DOI 10.1007/978-3-030-94343-1_9 `[VERIF]`, con preprint (KU Leuven BPI workshop 2021) `[VERIF]` y código público (github.com/t-lichtenstein/attribute-driven-case-notion-discovery) `[VERIF]`. Usa **atributos opcionales** para descubrir la noción de caso y emite un XES usable. Soporta comportamiento cíclico `[VERIF-snip]`. **Este es el trabajo más directamente análogo al problema de referencia** dentro del tema 4.
  - "Uncertain Case Identifiers in Process Mining: A User Study of the Event-Case Correlation Problem on Click Data", arXiv:2204.04164 `[VERIF]`; y "Resolving Uncertain Case Identifiers in Interaction Logs: A User Study", arXiv:2212.00009 `[VERIF]`. Relevante metodológicamente: cuando no hay ground truth de case ID, **se evalúa con estudio de usuarios**, no con métricas automáticas.

### 4.3 Object-centric process mining (OCPM / OCEL)
- **OCEL 1.0** — "OCEL: A Standard for Object-Centric Event Logs", Springer DOI 10.1007/978-3-030-85082-1_16 `[VERIF]`.
- **OCEL 2.0** — arXiv:2403.01975 `[VERIF]`; sitio https://www.ocel-standard.org/ `[VERIF]`.
- **Motivación verificada** `[VERIF-snip]`: forzar un único case notion produce **convergencia** (un evento se duplica en varias instancias) y **divergencia** (imposibilidad de separar eventos de la misma actividad dentro de un caso que no están causalmente relacionados). OCEL relaja el supuesto de un evento ↔ un caso: un evento se relaciona con **varios objetos tipados**.
- **Comparativa y refinamiento de especificaciones:** "Object-Centric Event Logs: Specifications, Comparative Analysis and Refinement", arXiv:2405.12709 `[VERIF]`.
- **Scopes de proceso sobre OCEL:** "Enriching Object-Centric Event Data with Process Scopes", arXiv:2508.18830 `[VERIF]`.
- **IoT-enhanced logs:** arXiv:2506.21300 `[VERIF]`; "Extended Event Log", arXiv:2412.18012 `[VERIF]`.

**Por qué importa conceptualmente:** OCEL es el único formalismo del lote que admite explícitamente que "el caso" es una elección de perspectiva y no una propiedad del dato. Un evento noticioso involucra proyecto, empresa, comunidad, órgano regulador, tribunal — múltiples objetos tipados. Ese es exactamente el diagnóstico de convergencia/divergencia.
**Límite real:** OCEL sigue requiriendo **identificadores de objeto fiables**. Reemplaza "un case ID" por "muchos object IDs". Con 79,7% de cobertura de proyecto y resolución de entidades imperfecta en actores, el problema se traslada, no desaparece.

### 4.4 Trace clustering
- **Song, Günther, van der Aalst, "Trace Clustering in Process Mining"**, BPM Workshops 2008/2009, Springer DOI 10.1007/978-3-642-00328-8_11 `[VERIF]`.
- Encoding: "Trace encoding in process mining: A survey and benchmarking" `[VERIF]` (ResearchGate; venue `[DUDA]`, ≈2023).
- Hallazgos verificados `[VERIF-snip]`: el trace clustering es superior en retención de comportamiento del log; pero la evaluación se ha centrado en **fitness** descuidando **precision**, y sin equilibrar fitness/precision/complejidad "no habrá descubrimiento de conocimiento accionable"; y **no hay un enfoque único de extracción de features adecuado para todos los datasets**.
- "Process-Data Quality: The True Frontier of Process Mining", *ACM JDIQ*, DOI 10.1145/3613247 `[VERIF]`.

### 4.5 Extracción de event logs desde texto
- "Event Log Extraction for the Purpose of Process Mining: A Systematic Literature Review", Springer DOI 10.1007/978-3-030-44711-3_22 `[VERIF]`.
- "Extracting and Pre-Processing Event Logs", arXiv:2211.04338 `[VERIF]`.
- **"Event Log Extraction for Process Mining Using Large Language Models"**, Springer DOI 10.1007/978-3-031-81375-7_4 `[VERIF]` (2025). Conclusión reportada `[VERIF-snip]`: las herramientas de extracción asistida por LLM "muestran potencial, especialmente cuando hay conocimiento de dominio y de datos disponible", y amplían el acceso a la extracción reduciendo la dependencia de habilidades técnicas.
- "Extracting Semantic Process Information from the Natural Language in Event Logs", Springer DOI 10.1007/978-3-030-79382-1_4 `[VERIF]`.
- **"Multimodal Event Log Construction for Process Mining: Instantiating a Reference Architecture"**, Springer DOI 10.1007/978-3-032-28316-0_9 `[VERIF]` (2025). Arquitectura de referencia con cinco funciones: **parsing, abstracción/concretización, extracción, integración, enriquecimiento**, con componentes *human-in-the-loop* `[VERIF-snip]`.
- Afirmación epistemológicamente central, verificada `[VERIF-snip]`: *"la extracción de un event log es en sí misma un acto de modelado: el analista debe elegir conscientemente qué rasgos del dato crudo describen qué comportamiento de qué entidades"*. Esta frase es la mejor justificación bibliográfica disponible para que la definición de "proceso" sea una decisión declarada y auditable, no un output de algoritmo.

### 4.6 Vacío
**No encontré ningún trabajo de process mining aplicado a noticias de prensa para reconstruir procesos sociales de largo plazo.** Las aplicaciones fuera del ámbito de negocio verificadas son salud, IoT, manufactura, logística, y sistemas de colaboración empresarial ("Event Abstraction for Enterprise Collaboration Systems to Support Social Process Mining", arXiv:2308.04396 `[VERIF]` — nótese que "social" aquí significa *software social corporativo*, no procesos sociales). "Process mining beyond workflows", *Information Systems* `[VERIF]` (ScienceDirect S016636152400054X) es el trabajo que más se acerca a discutir la expansión de dominio.

---

## 5. Case-Based Reasoning (CBR) y la noción de "caso"

- **Canónico:** Aamodt & Plaza, "Case-Based Reasoning: Foundational Issues, Methodological Variations, and System Approaches", *AI Communications* 7(1):39–59, 1994 `[VERIF]` (IOS Press; ACM DL 10.5555/196108.196115).
- Ciclo **R4**: Retrieve → Reuse → Revise → Retain `[VERIF-snip]`.
- **Kolodner, *Case-Based Reasoning*, 1993** `[MEM]`.
- **Estado actual:** "Review of Case-Based Reasoning for LLM Agents: Theoretical Foundations, Architectural Components, and Cognitive Integration", arXiv:2504.06943 `[VERIF]` (2025). Argumento reportado `[VERIF-snip]`: combinar comprensión lingüística de LLMs con razonamiento basado en memoria de CBR para mitigar alucinación y falta de retención; los agentes con CBR muestran adaptación acelerada "en dominios especializados con disponibilidad limitada de datos de entrenamiento".

**Qué aporta a la pregunta de la unidad de análisis:** CBR es la única tradición del lote donde **el "caso" es un objeto de primera clase con estructura declarada** (descripción del problema, solución, resultado) y donde su *indexación* —qué rasgos hacen a dos casos comparables— es el problema de investigación central, no un preprocesamiento. Eso es conceptualmente cercano a "Dominga es un caso", "Ventanas es un caso".
**Cómo se evalúa:** históricamente por utilidad en la tarea downstream (precisión de la solución recuperada, competencia de la case base), no por reconstrucción fiel del caso `[MEM]`. **No hay tradición de evaluar "¿está bien delimitado este caso?"** — se asume que el ingeniero de conocimiento lo delimitó.
**Limitación decisiva:** CBR presupone la case base dada. No es un método para *descubrir* casos en un corpus. Aprovechable como vocabulario y como disciplina de representación; no como algoritmo.

---

## 6. Clustering temporal / evolutivo y detección de puntos de cambio

### 6.1 Clustering evolutivo
- **Chakrabarti, Kumar & Tomkins, "Evolutionary Clustering", KDD 2006** `[MEM]` — el trabajo fundacional; formula el trade-off entre *snapshot quality* e *history cost*.
- **MONIC** (Spiliopoulou et al., KDD 2006) — framework de **transiciones de cluster**: survive, split, merge, absorb, appear/emerge, disappear `[MEM]` en la cita; la taxonomía "sobreviven, se dividen, se fusionan, emergen nuevos, o desaparecen" está `[VERIF-snip]`.
- "Uncovering the impact of outliers on clusters' evolution in temporal data-sets: an empirical analysis", *Scientific Reports* 2024 `[VERIF]` (nature.com/articles/s41598-024-75928-7; PMC11681016). Relevante: los outliers alteran materialmente las trayectorias de evolución de clusters `[VERIF-snip]` de la tesis.
- **Clustering incremental con clases emergentes/desaparecidas** en el sentido de *concept drift* / *novel class detection* en streams: literatura existe (Masud et al., Gama et al.) `[MEM]`. No la verifiqué esta sesión.

### 6.2 Detección de puntos de cambio
- **Aminikhanghahi & Cook, "A Survey of Methods for Time Series Change Point Detection"**, *Knowledge and Information Systems* `[VERIF]` (https://eecs.wsu.edu/~cook/pubs/kais16.2.pdf; DOI 10.1007/s10115-016-0987-z). Año: 2016 online / 2017 en volumen `[DUDA]`. Cubre métodos supervisados y no supervisados `[VERIF-snip]`.
- **"A Survey of Change Point Detection in Dynamic Graphs"**, *IEEE TKDE*, DOI 10.1109/TKDE.2024.3523857 `[VERIF]`. **Directamente pertinente**: puntos de cambio no en una serie escalar sino en la estructura de un grafo que evoluciona.
- "Online Network Change Point Detection With Missing Values and Temporal Dependence", *Journal of Time Series Analysis*, DOI 10.1111/jtsa.70023 `[VERIF]`. Relevante por tratar **valores faltantes** explícitamente.
- "Wasserstein-based identification of metastable states in time series data via change point detection and segment clustering", arXiv:2603.01989 `[VERIF]`. Patrón interesante: **CPD para segmentar + clustering de segmentos** — es decir, los "estados" (fases) se descubren como clusters de segmentos, no se postulan.
- "Local Exceptionality Detection in Time Series Using Subgroup Discovery", arXiv:2108.11751 `[VERIF]`.

### 6.3 Evaluación y limitaciones
- CPD no supervisado se evalúa contra puntos de cambio anotados; sin anotación, con métricas de verosimilitud/penalización (BIC-like) o con datos sintéticos `[MEM]`. Métricas típicas: F1 con ventana de tolerancia, *covering*, *annotation error*, *Hausdorff* `[MEM]` (esto viene de la línea de benchmarking de CPD, e.g. van den Burg & Williams `[DUDA]`).
- **Limitación crítica para 3.7k noticias en 26 años:** las series por caso son cortísimas y muy dispersas. La potencia estadística de CPD sobre una serie de conteos mensuales de un solo conflicto es baja; casi cualquier método detectará los picos de cobertura mediática, que son un artefacto de la §7, no del proceso.
- **Aprovechable:** (a) la taxonomía MONIC de transiciones (emergencia/desaparición/fusión/división) como **lenguaje descriptivo** de fases; (b) el patrón CPD→clustering de segmentos como forma de derivar fases sin postularlas; (c) el marco de CPD en grafos dinámicos.
- **No aprovechable:** presentar puntos de cambio detectados como hitos del proceso sin control por volumen de cobertura.

---

## 7. Pipelines OSINT y codificación de eventos de conflicto — el tema con la crítica más madura

### 7.1 Los sistemas
- **TABARI → PETRARCH → PETRARCH2.** Verificado `[VERIF]`: PETRARCH es el sucesor en Python de TABARI (github.com/openeventdata/petrarch; petrarch2; docs en petrarch.readthedocs.io). El proyecto Computational Event Data **migró a PETRARCH en 2014 y el trabajo en TABARI se detuvo ahí** `[VERIF-snip]`. Diccionarios TABARI/CAMEO en github.com/openeventdata/tabari_dictionaries `[VERIF]`.
- **EL:DIABLO** — Schrodt & Idris, "Three's a Charm?: Open Event Data Coding with EL:DIABLO, PETRARCH, and the Open Event Data Alliance" `[VERIF]` (Semantic Scholar; slides ISA 2014 en eventdata.parusanalytics.com). Sistema modular abierto para adquisición y codificación de noticias web, pensado para que **equipos pequeños generen datasets de eventos personalizados** `[VERIF-snip]`. Soporta TABARI y PETRARCH como coders.
- **GDELT** — Leetaru & Schrodt, "GDELT: Global Data on Events, Location and Tone, 1979–2012", ISA 2013 `[VERIF]` (http://data.gdeltproject.org/documentation/ISA.2013.GDELT.pdf).
- **ICEWS** — dataset de eventos políticos con codificación CAMEO `[MEM]`.
- **POLECAT + NGEC + PLOVER** — Halterman, Bagozzi, Beger, Schrodt, Scarborough, "Plover and Polecat: A New Political Event Ontology and Dataset" `[VERIF]` (https://andrewhalterman.com/files/PLOVER_POLECAT_Halterman_Bagozzi_Beger_Schrodt_Scarborough.pdf). POLECAT es el **sucesor de ICEWS**; NGEC **reemplaza los diccionarios extensivos por un conjunto flexible de anotaciones expertas**; PLOVER **reemplaza la ontología CAMEO** `[VERIF-snip]`.
  - **Esto es el "qué se abandonó" más importante del lote:** la aproximación de diccionarios de patrones verbales (TABARI/PETRARCH/CAMEO), tras ~25 años, fue reemplazada por clasificación basada en anotación experta + modelos de lenguaje. Y CAMEO —una ontología muy fina de ~20 categorías raíz y cientos de subcategorías `[MEM]`— fue reemplazada por una ontología deliberadamente **más gruesa** (PLOVER). El movimiento histórico fue *hacia menos granularidad ontológica*, no hacia más.
- **ACLED** — metodología pública en acleddata.com/methodology/sourcing `[VERIF]`; codificación humana con sourcing específico por país `[VERIF-snip]`.
- **MPEDS** — "MPEDS: Automating the Generation of Protest Event Data" `[VERIF]` (existencia); autoría Alex Hanna `[MEM]`. Enfoque semi-automatizado de PEA.
- **PEA semiautomatizada:** "Protest Event Analysis: Developing a Semiautomated NLP Approach", *American Behavioral Scientist*, DOI 10.1177/00027642211021650 `[VERIF]`.

### 7.2 La literatura crítica — verificada
**Sesgo de selección y descripción (sociología de movimientos):**
- **Earl, Martin, McCarthy & Soule, "The Use of Newspaper Data in the Study of Collective Action", *Annual Review of Sociology* 30:65–80, 2004** `[VERIF]` (DOI 10.1146/annurev.soc.30.012703.110603; PDF en users.ssc.wisc.edu). Distinción canónica **selection bias** (qué subconjunto de eventos se cubre) vs **description bias** (veracidad de la cobertura). Hallazgo matizador importante `[VERIF-snip]`: *la "hard news" del evento, si se reporta, tiende a ser relativamente precisa*; el sesgo se concentra en la "soft news" (impresiones e inferencias del periodista). McCarthy et al. (1998) identifican tres dimensiones del sesgo de descripción: **omisión, tergiversación, y framing** `[VERIF-snip]`.
- **Oliver & Myers / Oliver & Maney**, "Political Processes and Local Newspaper Coverage of Protest Events: From Selection Bias to Triadic Interactions", *AJS* 106(2) `[VERIF]` (journals.uchicago.edu/doi/10.1086/316964). Autoría exacta `[MEM]`. Tesis: la cobertura no es un filtro pasivo sino una **interacción triádica** entre movimiento, medios y autoridades.
- **Selección y descripción en contexto no occidental:** "Selection and Description Bias in Protest Reporting by Government and News Media on Weibo", *The China Quarterly* `[VERIF]` (Cambridge Core, ID E44070B483361636865F914AF2D722B6).
- **Hoffmann, "Lifting the Veil on the Use of Big Data News Repositories: A Documentation and Critical Discussion of a Protest Event Analysis"** `[VERIF]` (openaccess.city.ac.uk/id/eprint/28866). Autoría exacta `[DUDA]`.

**Validez de event data (ciencia política cuantitativa):**
- **Weidmann, "On the Accuracy of Media-based Conflict Event Data"**, *Journal of Conflict Resolution* 2015, DOI 10.1177/0022002714530431 `[VERIF]` (también kops.uni-konstanz.de). Compara UCDP-GED contra reportes militares SIGACT en Afganistán; la **precisión geográfica** de los eventos depende de la distancia al asentamiento mayor más cercano, y los eventos con pocos observadores tienen mayor inexactitud `[VERIF-snip]`.
- **Weidmann, "A Closer Look at Reporting Bias in Conflict Event Data"**, *AJPS* 2016, DOI 10.1111/ajps.12196 `[VERIF]`. Dato reportado: **solo 28,5% de los eventos letales iniciados por insurgentes en 2008 aparecen en noticias internacionales** (Afganistán) `[VERIF-snip]` — no leí el texto completo, tratar la cifra con esa cautela.
- **Hollenbach & Pierskalla, "A re-assessment of reporting bias in event-based violence data with respect to cell phone coverage"**, *Research & Politics* 2017 `[VERIF]` (DOI 10.1177/2053168017730687). Importante porque es una **réplica que matiza** un resultado previo sobre determinantes del sesgo.
- **Öberg & Yilmaz, "Measurement issues in conflict event data: Addressing some misconceptions about what drives differences between human-coded event datasets"**, *Research & Politics* 2025, DOI 10.1177/20531680251362440 `[VERIF]`. Argumenta que las diferencias entre datasets vienen de **definiciones, demandas de sourcing según el tipo de dato, y estrategias de manejo de incertidumbre/ambigüedad** `[VERIF-snip]`.
- **Eck, "In data we trust? A comparison of UCDP GED and ACLED conflict events datasets"**, *Cooperation and Conflict* `[VERIF]` (existencia vía ResearchGate); venue/año 2012 `[MEM]`.
- "Quantifying and Contextualizing Violent Collective Action Event Datasets", *Social Indicators Research* 2024, DOI 10.1007/s11205-024-03484-8 `[VERIF]`.
- **Radford, "Comparing GDELT and ICEWS Event Data"** `[VERIF]` (https://www.benradford.com/images/publications/GDELTICEWS.pdf).
- "Evaluating Automated Event Databases for Event Forecasting: A Comparative Analysis of GDELT and POLECAT", *Data* (MDPI), DOI 10.3390/data11070158 `[VERIF]`.
- "Research on the Development and Application of the GDELT Event Database", *Data* (MDPI) 10(10):158 `[VERIF]` (mdpi.com/2306-5729/10/10/158).
- "Assessing Reporting Delays in ACLED Conflict Event Data", arXiv:2603.25964 `[VERIF]`. Pertinente para series temporales: **el retraso de reporte es sistemático**, lo que sesga cualquier análisis de tiempo real o de fechas finas.

**Cifras sobre GDELT que circulan en fragmentos y que NO pude confirmar en texto completo** (las consigno como `[VERIF-snip]` / cautela alta): recall alto y precision baja con muchos falsos positivos; ausencia de mecanismo extensivo de poda frente a ICEWS que sí es "winnowed"; **precisión de campos clave ≈55% y redundancia hasta ≈20%**; conteos de protesta consistentemente mayores que ICEWS indicando más falsos positivos; y mayor varianza geográfica (protestas "en virtualmente cada localidad") vs ICEWS concentrado en centros poblados. Todo esto proviene de fragmentos de los papers MDPI/Radford arriba citados; **no reproducir estos números sin leer las fuentes**.

### 7.3 Qué es aprovechable
- **La tradición ACLED de sourcing declarado por país** es el modelo metodológico correcto para un corpus nacional: la unidad de análisis no es "el mundo" sino un ecosistema mediático caracterizado explícitamente.
- **La distinción selection/description bias de Earl et al.** y el matiz de que la "hard news" (quién, dónde, cuándo, qué acción) es relativamente fiable mientras la interpretación no lo es. Esto tiene consecuencia directa: las columnas extraídas de tipo hard (fecha, lugar, tipo de acción, actores) tienen mejor pronóstico de validez que cualquier columna interpretativa.
- **La lección histórica de CAMEO→PLOVER:** ontologías más gruesas y anotación experta ganaron sobre diccionarios finos.
- **El retraso de reporte y la endogeneidad cobertura↔conflicto** como variables a controlar, no ignorar.
- **No aprovechable:** GDELT/ICEWS como fuente o benchmark para el caso chileno-español. Su cobertura en español de conflictos socioambientales locales es previsiblemente mínima y su precisión de geolocalización peor lejos de centros urbanos `[VERIF-snip]` — exactamente donde ocurren estos conflictos.

### 7.4 Trabajo local/regional pertinente (contexto, no método)
- **"Following Socio-Environmental Conflict Narratives About Energy Transition in Chile: A Spatio-Temporal Analysis Using Dynamic Topic Modeling"**, CEUR-WS Vol-4202, paper 5 `[VERIF]` (https://ceur-ws.org/Vol-4202/paper5.pdf); también SSRN abstract 6629520 con autoría Rieger, Muñoz, Grönberg, Lange, Ojeda-Pereira, Briceño, Nass, Stahl, Cassola, Rojas-Córdova, Keith-Norambuena, Lufin, Campos Medina, Herrera-León `[VERIF]`. Corpus reportado: **1.996 noticias validadas, 2011–2025** `[VERIF-snip]`.
- **"Web Scraping Chilean News Media: A Dataset for Analyzing Social Unrest Coverage (2019–2023)"**, *Data* (MDPI) 10(11):174 `[VERIF]`. Recurso de corpus chileno en español — potencial fuente de datos externos o de validación de cobertura.
- **"Online Media Coverage of Environmental Protest in Chile: Challenging the Protest Paradigm?"**, *Environmental Communication* 20(3) `[VERIF]` (DOI 10.1080/17524032.2025.2535978). Directamente sobre el **protest paradigm** en el caso chileno: evidencia sobre cómo los medios chilenos cubren protesta ambiental. Es la fuente más pertinente para argumentar sesgo de cobertura *en este corpus específico*.
- **EJAtlas** — **2.100 casos** de conflictos de distribución ecológica, ICTA-UAB `[VERIF]` (uab.cat / ictaweb.uab.cat). Es el ejemplo existente más claro de una base de datos donde **la unidad es el "caso" de conflicto**, delimitado por codificadores humanos y activistas. No es automático, pero es la referencia de *qué cuenta como un caso* en este campo.

---

## 8. Information Extraction moderna sobre documentos

### 8.1 Schema-guided IE con LLMs
- **OneKE** — sistema dockerizado de extracción de conocimiento basado en agentes LLM guiado por esquema `[VERIF-snip]`; `[DUDA]` en autoría/venue.
- **EventRL** — "Enhancing Event Extraction with Outcome Supervision for Large Language Models", arXiv:2402.11430 `[VERIF]`.
- **SMADE-IE** — "Sparse Multi-Agent Framework with Evidence-Driven Debate for Zero-Shot Information Extraction", arXiv:2606.04691 `[VERIF]`. Nótese "evidence-driven".
- **"Extracting Events Like Code: A Multi-Agent Programming Framework for Zero-Shot Event Extraction"**, arXiv:2511.13118 `[VERIF]`.

### 8.2 Evaluación de fidelidad, spans y alucinación — lo más nuevo y lo más útil
- **ExtractBench** — "A Benchmark and Evaluation Methodology for Complex Structured Extraction", arXiv:2602.12247 `[VERIF]`. Empareja **35 documentos PDF con JSON Schemas y etiquetas gold anotadas por humanos**, produciendo **12.867 campos evaluables** `[VERIF-snip]`. Principio de diseño explícito y muy pertinente: la evaluación debe ser **sensible al tipo de campo** y debe **distinguir omisión de alucinación** vía semántica explícita de `missing`/`null` `[VERIF-snip]`.
- **"Beyond Document Grounding: Span-Level Hallucination Detection over Code, Tool Output, and Documents"**, arXiv:2607.00895 `[VERIF]`. Benchmark unificado con **74.285 ejemplos** nuevos más ejemplos convertidos de benchmarks RAG existentes; detectores `LettuceDetect-Qwen-2B` y `LettuceDetect-mmBERT-base` (307M) `[VERIF-snip]`. La detección de alucinación **a nivel de span** es la primitiva técnica que corresponde a "extracción con evidencia".
- **HaluEval** — QA, diálogo con conocimiento, y summarization; ≈35.000 muestras incluyendo 5.000 prompts reales anotados por tres anotadores `[VERIF-snip]`; ACL 2023 `[MEM]`.
- **HalluLens**, ACL 2025 `[VERIF]` (https://aclanthology.org/2025.acl-long.1176.pdf).
- **RelationalFactQA**, arXiv:2505.21409 `[VERIF]`.
- Lista curada: github.com/EdinburghNLP/awesome-hallucination-detection `[VERIF]`.

### 8.3 IE para ciencias sociales (puente con §7)
- **Halterman et al., "Codebook LLMs: Evaluating LLMs as Measurement Tools for Political Science Concepts"**, arXiv:2407.10747 `[VERIF]`; discusión del autor en andrewhalterman.com `[VERIF]`. Reúnen **codebooks reales de ciencia política** (eventos de protesta, violencia política, manifiestos) con sus textos y etiquetas humanas `[VERIF-snip]`. Hallazgo clave `[VERIF-snip]`: el prompting zero-shot directo **sobre-depende de palabras gatillo** y suele clasificar mal; el desempeño zero-shot "es a menudo inadecuado" para aplicaciones de ciencia política.
- **"When Better Codebooks Are Not Enough: Predictive Performance and Behavioral Reliability in LLM Political Event Coding"**, arXiv:2606.06781 `[VERIF]`. El título mismo es el hallazgo: mejorar el codebook no basta; hay un problema de **fiabilidad conductual** (consistencia del comportamiento del codificador LLM) separable del desempeño predictivo.
- "Benchmarking LLMs in Political Content Text-Annotation", arXiv:2409.09741 `[VERIF]`. Gold standard con etiquetas humanas sobre toxicidad/incivilidad en un dataset de eventos de protesta `[VERIF-snip]`.
- "LLMs outperform outsourced human coders on complex textual analysis", *Scientific Reports* 2025 `[VERIF]` (nature.com/articles/s41598-025-23798-y). Contrapeso: en análisis textual complejo, LLMs superan a codificadores humanos externalizados. Tensión no resuelta con los dos anteriores; ambas posiciones están en la literatura.

### 8.4 Narrativa y timelines (puente con §1 y §6)
- **"A Survey on Event-Based News Narrative Extraction"**, *ACM Computing Surveys* 2023, DOI 10.1145/3584741, arXiv:2302.08351 `[VERIF]`. **Es la revisión más pertinente del lote entero para el problema de referencia.** Sitúa Topic Detection and Tracking (TDT) y Timeline Summarization (TLS) como campos hermanos de la extracción de narrativa noticiosa `[VERIF-snip]`.
- **Chambers & Jurafsky, narrative event chains** — relaciones narrativas entre eventos que comparten argumentos correferentes, aprendidas de forma no supervisada, evaluadas con la tarea **narrative cloze** `[VERIF-snip]`; ACL 2008 `[MEM]`.
- **MAVEN-ERE** — "A Unified Large-scale Dataset for Event Coreference, Temporal, Causal, and Subevent Relation Extraction", arXiv:2211.07342 `[VERIF]`. Contiene la anotación de **relación subevento**, que es la primitiva formal más cercana a "este evento pertenece a este proceso mayor".
- **Event StoryLine Corpus** — benchmark de relaciones causales y temporales `[VERIF-snip]`; Caselli & Vossen `[MEM]`.
- "Storyline Detection and Tracking Using Dynamic Latent Dirichlet Allocation" `[VERIF]` (Semantic Scholar, actas de workshop de storylines/EVENTS); autoría/año exactos `[DUDA]`.
- **SToRe** — "Storyline-based summarization for news topic retrospection", *Decision Support Systems* `[VERIF]` (ScienceDirect S0167923607000930). Identifica eventos y sus relaciones bajo un tópico noticioso y compone un **resumen de storyline mostrando la evolución del evento**, con tres funciones: identificación de eventos, construcción de la storyline principal, y resumen `[VERIF-snip]`.
- "Salience-Aware Event Chain Modeling for Narrative Understanding", EMNLP 2021 `[VERIF]` (aclanthology.org/2021.emnlp-main.107.pdf).
- **NECE** — "Narrative Event Chain Extraction Toolkit", arXiv:2208.08063 `[VERIF]`.

**Cómo se evalúa TLS/storyline (importante):** con timelines de referencia y métricas ROUGE alineadas por fecha, y con métricas de alineamiento de fechas `[MEM]` (línea Tran et al. / Martschat & Markert `[DUDA]`). Es decir: **también requiere gold standard**, aunque un gold standard de *timeline* es mucho más barato de construir a mano para 5 casos conocidos que un gold standard de cuádruplas.

### 8.5 Limitaciones para el problema de referencia
- **Español:** ninguno de los benchmarks de IE/alucinación citados es en español. `[Vacío]`
- **Documentos periodísticos largos y multi-documento:** ExtractBench es intra-documento (PDF → JSON). La agregación **cross-document con correferencia de eventos** es el cuello de botella real y su evaluación es mucho menos madura.
- **Aprovechable directamente:** (a) el principio ExtractBench de distinguir omisión de alucinación con semántica `null` explícita; (b) exigir **span de evidencia** para cada campo extraído y evaluar la extracción a nivel de span; (c) medir **fiabilidad conductual/estabilidad entre corridas** (converge con ATOM §1.2 y con arXiv:2606.06781); (d) construir un gold standard pequeño estilo "codebook" con etiquetas humanas en lugar de esperar uno grande.
- **No aprovechable:** asumir que zero-shot con un buen prompt es suficiente; la literatura de ciencia política dice explícitamente que no `[VERIF-snip]`.

---

## Síntesis transversal: la pregunta de la unidad de análisis

| Tradición | ¿Qué es la unidad? | ¿Quién la define? | ¿Se evalúa su delimitación? |
|---|---|---|---|
| TKG | cuádrupla hecho+tiempo | el esquema de relaciones | No |
| TGNN | nodo + evento de interacción | el grafo dado | No |
| Descubrimiento causal | variable/serie temporal | el analista | No |
| Process mining clásico | **case ID** | el sistema fuente | No — se presupone |
| Case notion discovery | case ID inferido | algoritmo + atributos | Con **estudios de usuario** `[VERIF]` |
| OCPM / OCEL | evento ↔ **múltiples objetos tipados** | el analista, explícitamente | Parcial |
| CBR | **el caso** (objeto de 1ª clase) | el ingeniero de conocimiento | No |
| Clustering evolutivo | cluster con transiciones | el algoritmo | No (sin ground truth) |
| Event data (ACLED/GDELT) | **el evento** | codebook + codificadores | Sí — extensamente (§7.2) |
| EJAtlas | **el caso de conflicto** | codificadores humanos/activistas | No sistemáticamente |
| Narrative/TLS | **storyline / cadena de eventos** | anotadores | Sí, con timelines de referencia |

Solo tres tradiciones tratan la delimitación de la unidad como problema evaluable: **case notion discovery** (con estudios de usuario), **event data validity** (con benchmarks externos tipo SIGACT), y **timeline summarization** (con timelines de referencia). Las tres son las más pertinentes metodológicamente, y ninguna de las tres es una tradición de grafos neuronales.

---

## Lo que NO pude verificar

1. **Todos los datos numéricos sobre GDELT** (≈55% de precisión en campos clave, ≈20% de redundancia, conteos de protesta relativos a ICEWS): provienen de fragmentos de búsqueda de los papers MDPI y de Radford, no de lectura del texto. No usar sin leer las fuentes.
2. **La cifra 28,5% de Weidmann 2016**: `[VERIF-snip]`, no leída en el original.
3. **El contenido detallado del survey "Event-Centric Temporal Knowledge Graph Construction"** (MDPI *Mathematics* 11(23):4852): el servidor devolvió 403. Solo verifiqué la existencia y el venue por URL.
4. **Título exacto, venue y año de Poursafaei et al. 2022.** El contenido (6 datasets nuevos, 2 estrategias de negative sampling, >95% AP en Wikipedia/Reddit) está verificado por fuentes secundarias; el título "Towards Better Evaluation for Dynamic Link Prediction" y el venue NeurIPS 2022 D&B son `[MEM]`.
5. **Cifras de tamaño de ICEWS14/ICEWS18/GDELT-TKG** (número de cuádruplas, entidades, relaciones): no las verifiqué, por eso no las escribí.
6. **Chakrabarti et al. KDD 2006 y MONIC (Spiliopoulou et al. KDD 2006):** no verificados esta sesión. La taxonomía de transiciones sí está corroborada por fuente secundaria.
7. **Alpha miner e Inductive Miner:** citas de memoria, no verificadas.
8. **Autoría de MPEDS (Alex Hanna), de la Oliver & Myers AJS, y de Hoffmann (2022):** `[MEM]`/`[DUDA]`.
9. **Métricas estándar de evaluación de TLS y de CPD** (ROUGE alineado por fecha, covering, annotation error): `[MEM]`.
10. **Si existe algún trabajo de process mining sobre prensa para procesos sociales:** busqué y no encontré, pero una búsqueda no exhaustiva no es prueba de inexistencia. Trátese como "no encontrado", no como "no existe".
11. **Literatura de concept drift / novel class detection en streams** (Masud, Gama): citada de memoria, no verificada.
12. **Nada sobre benchmarks en español** en ninguno de los ocho temas: la ausencia es consistente en todas mis búsquedas, pero no busqué específicamente en fuentes hispanohablantes (SEPLN, IberLEF), que es donde estarían si existen.

---

## Vacíos reales de la literatura

1. **No existe una tarea formalizada de "descubrimiento de procesos de largo plazo desde texto".** Process mining descubre modelos *dado* un log; TLS produce timelines *dado* un tópico; TKG produce hechos *sin* agruparlos. El paso de "eventos extraídos" a "procesos delimitados" no tiene nombre, benchmark ni métrica en ninguna de las ocho literaturas.
2. **El case notion discovery está resuelto solo para logs de sistemas de información.** Los atributos disponibles ahí (IDs de sesión, claves foráneas, órdenes de compra) son de una naturaleza distinta a los atributos extraídos de prensa por LLM, que son ruidosos, incompletos y no identificadores. Nadie ha estudiado el problema con atributos de esa calidad.
3. **No hay puente entre object-centric process mining y datos de eventos de ciencias sociales.** OCEL resuelve exactamente el problema conceptual (un evento pertenece a varios "casos" según la perspectiva) y nadie lo ha aplicado a conflictos, movimientos sociales o política contenciosa.
4. **La evaluación sin gold standard es un vacío metodológico admitido, no resuelto.** Las tres alternativas que la literatura ofrece —estudios de usuario (case notion discovery), benchmarks externos (Weidmann/SIGACT), y métricas intrínsecas de estabilidad/exhaustividad (ATOM)— son cada una parcial. No hay consenso ni protocolo.
5. **El régimen de "miles, no millones" de documentos es un desierto.** Toda la maquinaria de TKG y TGNN está calibrada para órdenes de magnitud mayores, y los baselines triviales de repetición ganan justamente donde hay poca señal (§1.3, §2.2). Este es un vacío de método, no solo de datos.
6. **Horizontes de 10+ años no se evalúan en ninguna parte.** TKG forecasting evalúa uno o pocos pasos; TGNN evalúa el siguiente enlace; CPD evalúa segmentación de una serie. La "trayectoria de un proceso de 12 años" no es una tarea existente.
7. **La endogeneidad medición↔fenómeno está diagnosticada pero no corregida.** La literatura de event data validity (§7.2) documenta con precisión que la cobertura mediática es un proceso con su propia dinámica. Ninguna de las literaturas de grafos, procesos o causalidad incorpora ese diagnóstico en sus modelos. Es una desconexión estructural entre dos comunidades que citan datos comunes (GDELT/ICEWS) sin compartir los caveats.
8. **Español y contextos no anglófonos:** cero benchmarks encontrados en TKG, TGNN, process mining desde texto, IE estructurada o detección de alucinación. La única producción pertinente en español/Chile es de corpus y de topic modeling, no de grafos ni de procesos.
9. **Nadie evalúa si un "caso" está bien delimitado.** EJAtlas tiene 2.100 casos delimitados por humanos y no hay, que yo haya encontrado, estudio de fiabilidad inter-codificador sobre esas delimitaciones. CBR presupone la case base. Es el vacío más de fondo: la unidad de análisis del campo entero es un artefacto sin teoría de la medición.

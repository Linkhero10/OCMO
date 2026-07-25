# Tercera generación (consolidado) — arquitectura científica para reconstruir procesos socioambientales desde prensa

**Fecha:** 2026-07-24. **Rol:** comité científico adversarial independiente.
**Encargo:** no continuar HEBRA ni FTD, sino responder cómo debería diseñarse hoy, desde cero,
un sistema científicamente defendible; y antes de construir nada, intentar destruir lo existente.

> ✅ **VERSIÓN CONSOLIDADA.** Todas las correcciones del 2026-07-25 están integradas en el
> cuerpo de este documento. Es la versión de uso (reuniones, tesis, envío a terceros).
> El registro histórico —el informe con sus errores originales más la adenda que los retira—
> se conserva en `INFORME_TERCERA_GENERACION_2026_07_24.md` y
> `ADENDA_CORRECCIONES_2026_07_25.md`, para trazabilidad.
>
> <details><summary>Qué se corrigió (resumen)</summary>
>
> Se retiraron dos afirmaciones factuales falsas (pérdida irreversible de codificación;
> duplicados de `content_hash`); se corrigió el diagnóstico sobre `llm_contentious_action_type`;
> se reformuló la conclusión temporal; se precisó el estatus de ARI/NMI; se reparó como dilema
> el argumento de las particiones cruzadas; se acotó lo refutado en la identidad referencial;
> se acotó el papel de OCEL; y se reescribió el criterio de refutación de la capa de actos.
> Detalle completo en la adenda.
>
> </details>
>
> <!-- adenda original:
> (`ADENDA_CORRECCIONES_2026_07_25.md`) que **retira dos afirmaciones de §1.4**
> (pérdida irreversible de codificación; duplicados de `content_hash`), **corrige el diagnóstico
> de §6.3 sobre `llm_contentious_action_type`**, **reformula §1.1** (el corpus no identifica
> recuperación frente a incidencia real), **precisa §4.1** (ARI/NMI están definidos pero
> carecen de validez de constructo), **repara como dilema el argumento de §2.1**, **acota §5.4**
> (lo refutado es la clave de proyecto, no la identidad referencial en general), **acota §6.1**
> (OCEL es infraestructura, no ontología) y **reescribe el criterio de refutación de §7.4**.
> Léase junto con ella y con `DESCRIPTIVOS_CORPUS_3742.md`. -->

**Estatus epistémico** (convención heredada del informe de cierre, que se mantiene):
**[EV]** evidencia observada · **[CD]** cálculo determinista reproducible · **[INF]** inferencia ·
**[DT]** decisión teórica · **[REC]** recomendación.

---

## 0. Cómo se produjo este informe

Siete subagentes especializados, cada uno con una responsabilidad única y sin acceso al
trabajo de los demás. Todos sus informes están en `subagentes/` y toda afirmación importante
de este documento remite a uno de ellos o a un cálculo del agente principal.

| Agente | Responsabilidad única | Producto | Estado |
|---|---|---|---|
| FISCAL | Intentar demostrar que HEBRA y FTD son conceptualmente incorrectos | `FISCAL_acusacion.md` | Completo |
| ONTOLOGÍA | Construir una ontología desde cero, sin evaluar sistemas | `ONTOLOGIA_propuesta.md` | Completo |
| ARQ_A | Tres familias construibles en 4–8 meses por una persona | `ARQ_A_construibles.md` | Completo |
| ARQ_B | Tres familias con mandato de romper supuestos | `ARQ_B_ruptura.md` | Completo |
| EXPERIMENTAL | Aparato probatorio, independiente de la arquitectura | `EXPERIMENTAL_diseno.md` | Completo |
| LIT_B | Grafos temporales, process mining, OSINT, IE | `LIT_B_grafos_procesos.md` | Completo |
| LIT_A | TDT, event/storyline detection, DTM, narrativa | `LIT_A_eventos_narrativa.md` | **En ejecución** |
| Agente principal | Evidencia empírica propia sobre el corpus, arbitraje y síntesis | `PRINCIPAL_evidencia_corpus.md` + este informe | Completo |

**Nota de honestidad procedimental.** Una primera tanda de agentes murió por límite de
sesión; seis alcanzaron a escribir su informe antes de caer, uno no y fue relanzado. Ningún
resultado de este informe depende del agente pendiente, cuyo lote es bibliográfico.

**[DT]** El agente principal **no** delegó la crítica de HEBRA/FTD y luego la firmó: generó
evidencia empírica propia y original sobre el corpus base (§1), que en dos puntos **contradice
o supera** lo que el informe de cierre y ambos sistemas establecieron. Esa evidencia es la
que arbitra el desacuerdo entre los arquitectos (§5.4).

---

## 1. Evidencia nueva: lo que dice el corpus y nadie había medido

Todo lo de esta sección es cálculo directo sobre
`06_base_actual_fusionada_3742_incluidas.csv` (3.742 × 75). Detalle y reproducción en
`subagentes/PRINCIPAL_evidencia_corpus.md`. **No proviene de HEBRA, de FTD ni del informe de
cierre.** Es el hallazgo más consecuente de todo este ejercicio, porque no depende de ninguna
disputa conceptual.

### 1.1 [CD] El corpus no puede sostener afirmaciones sobre temporalidad larga

| Tramo | Documentos | % del corpus |
|---|---:|---:|
| 2000–2011 | 69 | 1,9 % |
| 2012–2017 | 390 | 10,4 % |
| 2018–2021 | 832 | 22,2 % |
| 2022–2026 | 2.434 | 65,0 % |

Mediana del año de publicación: **2023**. Solo el 12,3 % del corpus es anterior a 2018. La
densidad crece ~15× entre 2014 y 2025, **y la pendiente aparece en los dos regímenes de
recolección** (`historico_completo`: 40 documentos en 2014, 320 en 2025).

**[INF]** O el conflicto socioambiental chileno se multiplicó por quince en once años, o el
instrumento de recolección —scraping sobre índices de buscador— tiene sesgo de recencia
severo. **[CD] Datos adicionales acotan el mecanismo pero no lo identifican:** el crecimiento
es sobre todo **compositivo** —los medios distintos activos por año pasan de 12 (2011) a 192
(2025), ×16, mientras los documentos por medio solo pasan de 1,83 a 3,61, ×2— y **no hay
evidencia de decaimiento de enlaces**: la mediana de caracteres del texto recuperado es plana
en veinticinco años (3.208–4.215 según el tramo), de modo que los documentos antiguos que
sobreviven no son de peor calidad que los recientes.

**[INF] Formulación admisible, y es más débil que la tentadora:** *el corpus no permite separar
cambios en la incidencia o saliencia del conflicto de cambios en la probabilidad de recuperación
documental.* No debe afirmarse que el instrumento tiene sesgo de recencia: es una de varias
explicaciones compatibles, junto con la proliferación real de medios digitales chilenos y el
aumento real de saliencia del tema.

**[INF] Consecuencia, y es la más grave de todo el informe:** los recuentos de episodios por
año **no son comparables a lo largo del periodo**. Toda medición de *intensidad*, *silencio*,
*latencia*, *cierre* y *reactivación* está confundida con la probabilidad de recuperación del
documento, que es función del año. Un silencio de 2018–2020 puede ser del proceso o del
índice, y **este corpus no contiene la información necesaria para distinguirlos**. La
trayectoria T0092, exhibida como continuidad de 14 años (203 documentos, 2012→2026), tiene
casi toda su masa documental en los últimos cuatro.

**[INF]** Esto no refuta a HEBRA ni a FTD: los precede. Es un problema de **identificación**,
no de algoritmo. Ninguna arquitectura sobre este corpus, por buena que sea, puede producir
una afirmación defendible sobre latencia o reactivación sin un modelo explícito de cobertura.
El agente ONTOLOGÍA llega a la misma conclusión por vía conceptual y es categórico: *«con
prensa sola no tiene solución… la ausencia de cobertura y la ausencia de acontecimiento son
observacionalmente equivalentes»*.

### 1.2 [CD] La identidad por nombre no tiene punto de calibración

Este es el mecanismo de agrupamiento de HEBRA v3 (`base_key(llm_project_name)` como clave de
subhilo), replicado con normalización determinista.

| Coincidencia exacta de cadena normalizada | Valor |
|---|---:|
| Cobertura (`llm_project_name` no vacío) | 79,7 % (2.981 docs) |
| Grupos distintos | **1.409** |
| Grupos de tamaño 1 | **1.071 (76,0 %)** |
| Grupos con ≥10 documentos | 37 (cubren 959 docs) |
| Tamaño mediano | 1,0 |

Con fragmentación visible en los grupos mayores: `dominga` (124) y `proyecto dominga` (27)
son grupos distintos; `alto maipo` (81) y `proyecto hidroelectrico alto maipo` (21);
`faro del sur` (21) y `parque eolico faro del sur` (12).

Al corregirlo con la regla mínima que convierte la relación en partición —fusionar claves
cuyo núcleo de tokens es subconjunto del de otra, con **cierre transitivo**—:

| Tras la fusión | Valor |
|---|---:|
| Grupos: 1.409 → | **575** (−59,2 %) |
| Documentos que cambian de grupo | 1.958 (**65,7 %** de los docs con proyecto) |
| Grupo mayor resultante | `central a carbon ventanas i`, **379 documentos** |
| Segundo | `modificaciones proyecto pascua lama`, **259** |

**[INF]** El resultado no es que el umbral esté mal calibrado: es que **la identidad por
nombre no admite calibración**. La coincidencia exacta fragmenta; cualquier relajación
necesita cierre transitivo para producir una partición; y el cierre transitivo encadena
`A ⊂ B`, `B ⊂ C` hasta colapsar complejos industriales enteros. Entre los dos extremos se
mueve el 65,7 % de los documentos y no hay punto estable en medio.

Esto **confirma empíricamente y con datos del corpus completo** el argumento de no-monotonía
que el FISCAL construyó por vía lógica sobre la validación fuera de muestra (`bocamina i` vs
`bocamina ii` difieren en un carácter y deben separarse; `chimenea de enap` vs
`refineria bio bio` no comparten ningún token y deben unirse). Ninguna distancia de cadenas
produce ambas decisiones.

### 1.3 [CD] La abstención de HEBRA no es prudencia epistémica: es sesgo de representación

761 documentos (20,3 %) no tienen `llm_project_name` y abstienen por diseño. **No están
repartidos al azar.**

| Dimensión | Categoría | Sin proyecto | n |
|---|---|---:|---:|
| Tipo de conflicto | contaminación atmosférica | **44,7 %** | 47 |
| | contaminación ambiental | **40,7 %** | 59 |
| | impacto ambiental y social | 4,0 % | 50 |
| Escala territorial | bahía | **47,2 %** | 72 |
| | salar | **30,3 %** | 472 |
| | comuna | 14,7 % | 852 |
| | termoeléctrica | 2,0 % | 51 |
| | área protegida | 0,0 % | 74 |
| Repertorio de acción | declaración pública | 29,6 % | 81 |
| | denuncia | 28,1 % | 146 |
| | protesta | 22,2 % | 108 |
| | recurso judicial | 17,4 % | 172 |
| | reclamación formal | **6,7 %** | 60 |

**[INF]** El patrón tiene una sola lectura: el nombre de proyecto falta justamente donde el
conflicto **no tiene por objeto un proyecto**. Falta en la contaminación difusa de una bahía
(Quintero-Puchuncaví), falta en un salar (litio), falta en el repertorio de movilización
(protesta, denuncia, declaración) y no falta en el repertorio institucional formalizado ni
cuando el lugar *es* la instalación.

**[INF]** Un sistema con clave de proyecto conserva sistemáticamente el lado
jurídico-administrativo del conflicto y descarta sistemáticamente el lado contencioso y el
conflicto de escala territorial difusa. Son exactamente los dos casos donde el informe de
cierre documenta que se concentran los desacuerdos entre adjudicadores (bahía
Quintero-Puchuncaví-Concón, 8 pares; litio, 3 pares). **La estructura del error de HEBRA y la
estructura del desacuerdo entre evaluadores tienen la misma forma, y esa forma está en el
corpus antes que en cualquier algoritmo.** El agente ONTOLOGÍA, sin ver este cálculo, predijo
el mismo patrón y lo llamó *«el sesgo ingenieril que consiste en ver el conflicto donde hay un
proyecto evaluable»*.

### 1.4 [CD] Otros hechos con consecuencias de diseño

- **Anclaje institucional: mencionado, no identificable.** SEA/SEIA aparece en el 33,0 % de
  los documentos, Tribunal Ambiental en 16,2 %, SMA en 13,9 %, Corte Suprema en 11,9 %. Pero
  **RCA con número solo en el 2,4 %** y rol de causa en el **1,6 %**. **[INF]** El anclaje en
  expedientes externos **no puede hacerse extrayendo identificadores del texto**: es un
  problema de *record linkage* contra registros externos (nombre de proyecto + titular +
  comuna + fecha), no de extracción. Esto encarece la arquitectura F6 y hay que decirlo.
- **Concentración de fuentes.** 351 dominios; ausente en 29,6 % de los documentos. El más
  frecuente entre los identificados es **terram.cl (223)**, publicación de una ONG ambiental,
  por delante de La Tercera (168). Los diez primeros concentran el 57,7 %. **[INF]** El medio
  más representado es un actor del propio campo en disputa.
- **Codificación.** No hay pérdida irreversible: el recuento de U+FFFD es **0** en las ocho
  columnas examinadas. Sí hay **doble codificación reparable** (`Ã`) en 349 documentos de
  `contenido_completo` (9,3 %) y en 4–15 valores de cada columna `llm_*`; se repara con
  `.encode('latin-1').decode('utf-8')` y debe hacerse **antes** de cualquier normalización de
  cadenas.
- **Los campos `llm_*` de «tipo» no son taxonomías.** `llm_contentious_action_type` tiene
  **1.913 valores distintos** en cadena exacta (1.829 tras normalizar y reparar codificación),
  el 84 % de ellos con frecuencia 1, de hasta 14 palabras, y **el 36,2 % de las celdas contiene
  varias acciones a la vez** («protesta, huelga de hambre, corte de ruta»). `llm_conflict_type`
  tiene 2.588 valores y `llm_demandant_actor_type` 1.047. **[INF]** Que el propio extractor haya
  tenido que comprimir tres acciones en una celda en más de un tercio del corpus es **evidencia
  interna y directa de que la relación documento→acto es de muchos a muchos**, y de que el
  esquema de una fila por documento no puede representarla. HEBRA v3 reducía esos ~1.800 strings
  a siete `PROCEDURE_FAMILIES` sin medir el error de la reducción.
- **La cobertura del 100 % de la acción contenciosa es un artefacto de selección.**
  `llm_include` y `llm_contentious_action_present` son **constantes** (`True` en las 3.742
  filas): el archivo es posterior a un filtro que eliminó los negativos. **[REC]** La tasa de
  falsos positivos del extractor **no es estimable desde este CSV**; hay que auditar sobre la
  base candidata de 3.909 documentos.
- **El respaldo territorial cubre la mitad de lo que aparenta.** `llm_main_conflict_place_name`
  cubre 98,5 %, pero `geo_region` 57,3 %, `geo_provincia` 54,3 % y `geo_comuna` **52,8 %**.
- **`llm_confidence` no discrimina:** seis valores, mínimo 0,80, mediana 0,90.
- **Duplicación.** `content_hash` no tiene duplicados reales (1.570 no nulos, 1.570 únicos). La
  duplicación medible del corpus son **66 títulos normalizados repetidos**.
- **Truncamiento.** `contenido_completo` tiene máximo exactamente 32.767 caracteres: es el
  límite de celda de Excel, no una decisión metodológica.
- **Duplicados.** 66 títulos normalizados duplicados de 3.742.

---

## 2. La acusación: qué quedó demostrado

El FISCAL se impuso un estándar de prueba explícito: distinguir defecto de **implementación**
(a), defecto del **instrumento de validación** (b) y defecto **conceptual** (c), y aceptar
solo (c) como prueba. Construyó la mejor defensa posible de cada sistema antes de dictaminar.

| Cargo | Dictamen | Núcleo | Tipo |
|---|---|---|---|
| **C1** HEBRA conceptualmente incorrecto | **PROBADO** | Identidad = clase de equivalencia de un nombre, no monótona respecto de la identidad procesual; nivel 1 = clausura transitiva con ARI 0,05 bajo *edge-drop* del 10 %, descalificada por la evidencia que el propio diseño cita; **cero tiempo dentro del hilo** | (c) |
| **C2** FTD conceptualmente incorrecto | **PARCIAL** | Trayectoria = comunidad de modularidad, granularidad fijada por la topología del grafo (Bocamina: 1 clase para ≥5 procesos); abstención = escasez de vecindario, no indeterminación documental; `S(i,j)` compensatorio suma evidencias no conmensurables; bifurcación y fusión no representables. **Pero H1 no está refutada: está no evaluada** | (c), descontando (a) y (b) |
| **C3** Ambos resuelven el problema equivocado | **PARCIAL** | Es resolución de entidades (HEBRA) y clustering de grafo con restricción temporal (FTD); «reconstrucción de procesos» describe mal la tarea y arrastró la unidad de evaluación al par. **Pero es un subproblema necesario, no un problema equivocado**: el cargo cae en su forma fuerte | (c) en la descripción |
| **C4** Unidad de análisis equivocada | **PROBADO** | Átomo = pieza de prensa, sin capa de episodio, con la regla de deduplicación declarada y no implementada → la cobertura mediática entra como estructura del grafo; y la identidad procesual son **dos particiones cruzadas** | (c) |
| **C5** Confunden conflicto/expediente/episodio/política/territorio | **PROBADO** | La confusión está **codificada**: regla territorio→proyecto→subhilo; política y proyecto en el mismo nivel jerárquico; la ENL es macrohilo *y* subhilo hermano de un contrato específico tras eliminarse en v3 la salvaguarda de tipo que v2 tenía | (c), salvo el codebook que es (b) |

### 2.1 El argumento central, que vale más que los cinco dictámenes

**[INF]** El informe de cierre estableció en su §5.1.b que la identidad de proceso tiene dos
formas que **no coinciden**: institucional (continuidad de un expediente) y contenciosa
(continuidad de una disputa entre las mismas partes por el mismo bien). Lo dejó como
recomendación de ampliar la ontología (C10).

El FISCAL extrae la consecuencia formal que el informe no extrajo:

> Sea `R_c` la identidad contenciosa y `R_i` la institucional.
> **Rama 1.** Si `R_c` es una relación de equivalencia y **ninguna refina a la otra** —el
> vertedero de cenizas y el cierre de la unidad I son expedientes distintos dentro de un solo
> conflicto; una misma causa puede ser invocada por dos luchas distintas—, entonces **no existe
> ninguna partición única ni ningún árbol de particiones anidadas que represente a las dos**:
> un árbol exige refinamiento, y dos particiones cruzadas no lo tienen.
> **Rama 2.** Si `R_c` **no es transitiva** —A y B comparten actores y bien en disputa, B y C
> comparten territorio y repertorio, y A y C no son el mismo conflicto—, entonces `R_c` **no
> induce partición alguna**, y una partición es todavía menos adecuada que en la rama 1.
> **En ambas ramas: una partición de documentos es insuficiente.**

**[DT]** La demostración se enuncia como dilema y no presuponiendo dos particiones, porque la
transitividad de la identidad contenciosa es justamente lo dudoso. **[REC] Determinar en qué
rama estamos —¿es transitiva la identidad contenciosa?— es una pregunta empírica que ninguna
literatura ha planteado, y el piloto puede responderla.**

FTD produce una partición. HEBRA produce un árbol de dos niveles. **Ambos son estructuras
estrictamente menos expresivas que su objeto**, con independencia de todo umbral, todo
normalizador y todo codebook.

**[INF]** De ahí se sigue, sin datos adicionales, lo que el informe de cierre había observado
como coincidencia inexplicada: que el acuerdo entre adjudicadores se derrumbe **en el mismo
lugar** en los dos sistemas (FTD `boundary` 50 %, HEBRA Bocamina 37,5 %), y que la divergencia
Claude/GPT se concentre íntegramente en Bocamina —el caso con una identidad contenciosa y
cinco institucionales—. El criterio de Claude era continuidad de actor y sitio; el de GPT,
continuidad de expediente. **[DT] La formulación admisible es: la divergencia no puede
resolverse sin especificar primero la relación de identidad; los juicios de ambos adjudicadores
son compatibles con relaciones distintas y, por ello, no son directamente comparables.**
Afirmar que «ambos tenían razón» exigiría haber establecido que el instrumento preguntaba por
ambas relaciones, que cada uno aplicó correctamente una relación definida y que había evidencia
textual suficiente; nada de eso está establecido. Aun en esta versión débil, basta para retirar
P1 de la lista de preguntas empíricas: el informe de cierre lo trataba como desacuerdo de hecho
y no lo es.

**[REC]** P1 debe retirarse de la lista de preguntas empíricas pendientes y reformularse como
lo que es: la manifestación observable de una insuficiencia estructural.

### 2.2 Lo que el FISCAL no consiguió probar, y hay que consignar

- **No refutó que la resolución de referentes sea etapa necesaria** del problema correcto. Por
  eso C3 cae en su forma fuerte. «Resolvieron una etapa y la llamaron el todo» no es lo mismo
  que «resolvieron el problema equivocado».
- **No refutó H1 de FTD.** Nadie la ha evaluado. Convertir «no probado» en «conceptualmente
  incorrecto» habría sido un abuso del rol.
- **No probó que combinarlos sea inútil** — y señaló una consecuencia de su propia acusación
  que favorece a los acusados: si el problema es que se necesitan **dos particiones cruzadas**,
  entonces dos sistemas con criterios de identidad distintos son materia prima adecuada,
  **siempre que no se los obligue a converger en una sola partición**. La condición de
  complementariedad, así reformulada, es distinta de la que el dossier de FTD fijó en §15.4.

### 2.3 Ataque al informe de cierre

El FISCAL también atacó el informe que se le dio como evidencia, y encontró dos cosas:

- **Sobreafirmación residual:** §4.1 etiqueta como `[CD]` una reconstrucción cuya regla de
  mapeo se fijó **después** de observar el patrón de fallo (el propio informe lo admite solo
  en §9-P4); y §6.3 conserva «cota superior condicionada» pese a que §4.4 y R5 retiraron
  expresamente esa expresión. Contradicción interna no resuelta.
- **Subafirmación en el punto decisivo:** §5.1.b tenía el hallazgo más fuerte del informe y lo
  cerró con una recomendación tibia (C10, «incorporar la distinción a la ontología») en vez de
  extraer la consecuencia formal de §2.1.

**[EV]** Fuera de eso: *«No he encontrado en él ninguna cifra que no esté acompañada de su
condición de validez»*. La discrepancia del comité con el informe de cierre es de **alcance
conceptual**, no de honestidad métrica.

---

## 3. Desacuerdos dentro del comité — no se ocultan

### D1. ¿Cuál es la unidad mínima? — ONTOLOGÍA contra sí misma

ONTOLOGÍA elige el **acto contencioso datado**, no el documento, y lo justifica: *«si la
unidad es el documento, la variable dependiente de todo el sistema pasa a ser la atención
mediática, no la contención»*. Pero registra honestamente la alternativa defendible: el
documento es observable sin inferencia, y con él toda la maquinaria estándar de evaluación
queda disponible; la correferencia de actos es un paso inferencial adicional con error propio
y **hoy mal identificado**, porque no existe la fecha del acto, solo la de publicación.

**Arbitraje del agente principal: [DT] a favor del acto, con una condición dura.** Mi §1.1 es
el argumento decisivo: si la densidad documental crece 15× por razones del instrumento, contar
documentos es contar el instrumento. Pero la condición de ONTOLOGÍA es correcta y la elevo a
bloqueante: **sin extraer `fecha_del_acto` y una bandera `es_retrospectivo`, la capa de actos
no es implementable con garantías**. Es la extracción de mayor retorno marginal del proyecto y
debe hacerse antes que cualquier arquitectura.

### D2. ¿Identidad declarada o identidad emergente? — ARQ_A contra ARQ_B y contra el FISCAL

ARQ_A recomienda **F2, jerárquica multinivel con claves referenciales declaradas**, y su
argumento es fuerte: es la única familia que hace del nivel intermedio un objeto de primera
clase, resuelve gratis la reactivación (una clave sobrevive al silencio sin hacer nada), y da
una identidad citable —«el proceso Dominga» significa lo mismo en el capítulo 3 y en el 5—.

ARQ_B recomienda **F6, doble proceso**: trayectoria de estados latentes semi-markoviana atada
a referentes institucionales, más un **modelo explícito del canal mediático**, más anclas
externas (e-SEIA, SMA, tribunales ambientales, Diario Oficial). Su argumento: *«con un
instrumento no se puede separar la señal de la función de transferencia del instrumento»*, y
las anclas son un segundo instrumento con sesgo distinto que **identifica** el modelo de
observación, porque proveen periodos donde sabemos que el proceso estaba activo mientras la
prensa callaba.

El FISCAL, sin conocer a ninguno de los dos, ataca por adelantado a ARQ_A: la clave por nombre
es una clase de equivalencia no monótona respecto de la identidad procesual.

**Este desacuerdo lo resuelvo con datos, no por autoridad — y lo resuelve la precondición que
el propio ARQ_A escribió.** Ver §5.4.

### D3. ¿El registro administrativo es gold standard? — ARQ_B contra EXPERIMENTAL

ARQ_B advierte contra su propia propuesta: *«el registro administrativo no es un gold standard
del proceso sociológico. Es un segundo canal de observación con sesgo distinto. Si se lo
tratara como la verdad, S4 volvería con corbata»*. EXPERIMENTAL, en cambio, construye su
criterio de fracaso F8 sobre «expedientes ancla» y exige que vinculen ≥12 % del corpus.

**Arbitraje: [DT] ARQ_B tiene razón y EXPERIMENTAL debe corregirse.** El expediente es gold
para la **identidad institucional** y no lo es para la contenciosa. El registro no observa la
protesta, la asamblea, ni la negociación. Un gold anclado en expedientes que se use para
evaluar identidad contenciosa reintroduce exactamente el sesgo de mi §1.3. **[REC]** F8 debe
declarar explícitamente que el gold ancla evalúa una sola de las dos relaciones de identidad.

### D4. ¿Es el territorio señal fuerte o débil?

ONTOLOGÍA pondera el territorio deliberadamente bajo (0,15, y solo 0,05 a nivel
comuna/región) para evitar sobreagregación territorial, y reconoce la alternativa defendible:
el territorio es el campo más completo (98,5 %) y buena parte de la literatura sobre
conflictos socioambientales agrega por él. HEBRA, en cambio, lo usa como *fallback* para
generar la clave de proceso, que es lo que el FISCAL tipifica como conversión de tipo.

**Arbitraje: [DT] a favor de ponderación baja, pero con una excepción que ninguno de los dos
vio.** Mi §1.3 muestra que en escalas donde el territorio *es* el objeto en disputa —bahía
(47,2 % sin proyecto), salar (30,3 %)— el territorio no es una señal débil de identidad: es la
**única** disponible. La regla correcta no es «territorio bajo» sino **«territorio bajo cuando
hay proyecto, territorio como ancla primaria cuando el tipo de lugar indica que el objeto en
disputa es el territorio mismo»**. Esa condición es computable con `llm_main_conflict_place_type`.

### D5. ¿Se puede declarar latencia en tiempo real?

ONTOLOGÍA: no; solo retrospectivamente y en intervalos cerrados a ambos lados; una declaración
en línea es una predicción disfrazada de estado. ARQ_B: sí, porque en un modelo semi-markoviano
la duración en el estado `latente` es un parámetro con su propia distribución de cola pesada.

**Arbitraje: [DT] compatibles, y la aparente disputa es de vocabulario.** ARQ_B puede emitir un
*hazard de reactivación*; ONTOLOGÍA prohíbe emitir el *estado* «latente». Ambos coinciden en
que lo publicable es una probabilidad con incertidumbre, no una etiqueta. **[REC]** Prohibir la
etiqueta `latente` como salida del sistema; permitir `P(reactivación | t)` con intervalo.

---

## 4. Ontología: lo que adopto y lo que dejo abierto

La ontología completa —18 conceptos con definición, unidad de análisis, regla operacional,
condición de falsación e implementabilidad— está en `subagentes/ONTOLOGIA_propuesta.md`. Aquí
consigno solo lo que este comité **adopta como decisión** y lo que deja explícitamente abierto.

### 4.1 Adoptado

**[DT] A1 — El documento es evidencia, no unidad.** Un fallo de la Corte Suprema genera 15
documentos; un balance de fin de año reporta 8 actos de 5 procesos. La relación
documento→acto es **muchos a muchos**, y tratarla como uno a uno es un error *de tipo*, no de
precisión. Mi §1.1 lo convierte de principio en necesidad.

**[DT] A2 — La identidad es paramétrica.** No existe «el proceso»: existe
*proceso-bajo-una-relación-de-identidad*. Se declaran las dos (institucional y contenciosa) y
**su desalineación se reporta como hallazgo sociológico, no como ruido**. Esta es la respuesta
directa al §2.1 del FISCAL: no se elige entre las dos particiones cruzadas, se representan
ambas y se mide su discrepancia.

**[DT] A3 — Los procesos recubren, no particionan.** El objeto formal propuesto es

> `H = (V, P, ⊑, T, μ)` — `V` eventos; `P ⊆ 2^V` un **recubrimiento** con intersecciones
> permitidas; `⊑` un **orden parcial** de subsunción; `T` **aristas tipadas entre procesos**
> {sucesión, bifurcación, fusión, subsunción, interferencia}; `μ` **pertenencia graduada**.

**Corolario que hay que aceptar entero o no aceptar:** si el objeto no es una partición,
**ARI, NMI, pureza y V-measure carecen de validez de constructo respecto de él**. Están
perfectamente **definidas** sobre las particiones planas que HEBRA y FTD produjeron, y los
cálculos previos no son inválidos como descripción de esas salidas; lo que no existe es una
extensión estándar de ARI a recubrimientos blandos con solapamiento y anidamiento. Son, por
tanto, descriptivamente válidas para las salidas de ambos sistemas e **insuficientes para
validar el objeto multicapa**. Esto retira retrospectivamente el estatus de la comparación
HEBRA-vs-FTD por ARI (0,00–0,14) del informe de cierre: no era un resultado débil sobre el
objeto correcto, era un resultado sobre un objeto que ninguno de los dos debía producir.

**[DT] A4 — Lógica trivalente obligatoria.** Ningún predicado sobre intervalos sin eventos
puede ser binario. `indeterminado` es un resultado, no una falla.

**[DT] A5 — Todo predicado declara su unidad.** Prohibido predicar «latente», «cerrado» o
«fragmentado» sin decir *de qué*.

### 4.2 Dejado abierto, con la alternativa nombrada

1. **Bocamina I y II: ¿un proceso contencioso o dos?** ONTOLOGÍA los une (mismo bien, misma
   comunidad, misma empresa); la individuación por objeto material inmediato los separa (cada
   unidad con su RCA, su calendario y su negociación). **[DT] Bajo A2 la pregunta se disuelve:
   son un proceso contencioso y cinco institucionales, y esa razón 1:5 es el dato.** Es la
   única de las preguntas abiertas del informe de cierre que este comité cierra.
2. **Controversia como clase separada de conflicto**, frente a un continuo con «grado de
   indeterminación del marco» como atributo. ONTOLOGÍA mantiene la distinción y admite que es
   *«la ficha que más probablemente deba degradarse tras el primer contacto con los datos»*.
3. **Macroproceso como tipo de entidad separado**, frente a una sola escala con parámetro de
   resolución. El argumento de ONTOLOGÍA para postular dos tipos es concreto: hay eventos que
   pertenecen al nivel macro y a ninguna hoja (las intoxicaciones de Quintero, la promulgación
   de la ENL), y una jerarquía aglomerativa los obligaría a bajar a una hoja.

### 4.3 Lo que ninguna ontología sobre este corpus podrá representar

Consignado porque una tesis debe declararlo, no descubrirlo en la defensa: los conflictos
nunca cubiertos (su ausencia es indetectable desde el corpus); la distinción entre paz social
y silencio mediático; la trastienda (negociación privada, decisiones de no litigar); la
composición interna de las coaliciones; la intensidad y la escalada (no hay participantes,
duración, represión); el tiempo ecológico-material —el agotamiento de un acuífero, la
acumulación de metales en sedimento— que es un proceso **sin actos** y por tanto sin nodos, y
que con frecuencia es el fundamento del conflicto; y la reflexividad del corpus, porque la
prensa es participante y no solo observador.

---

## 5. Seis arquitecturas rivales y su arbitraje

### 5.1 Las tres construibles (ARQ_A)

| | F1 Grafos dinámicos | F2 Jerárquica multinivel | F3 Bayesiana generativa |
|---|---|---|---|
| **Proceso =** | Cadena de episodios: subgrafo conexo-en-el-tiempo | Nodo L2 en un DAG de 5 niveles, identidad por clave referencial | Entidad latente con nacimiento, muerte y emisiones |
| **Identidad** | Emergente y transitiva | **Declarada y auditable** | Posterior, inestable entre corridas |
| **Solapamiento** | Sí, nativo | Sí, por nivel | **No** (solo ambigüedad) |
| **Bifurcación/fusión** | **Nativas** | Registradas y fechadas | Torpes (muerte + nacimientos) |
| **Reactivación** | Aristas sin decaimiento | **Gratis por construcción** | **No identificable** |
| **Modo de fallo** | **Ovillo por hubs / confeti** | **Burocratización de claves**; sesgo estructural contra el pasado | **Posterior correcto e inútil**: el prior fabrica cierres |
| **Piso de anotación** | ~300 pares + 300 alias (el más bajo) | 200–400 claves curadas (el más alto) | 250 pares + elicitación de priors |
| **Meses** | 4 | 5–6 | 7–8, con riesgo de no cerrar |

Recomendación de ARQ_A: **F2**, con F1 como capa relacional encima y F3 solo como instrumento
de auditoría sobre la cabeza de ~40 procesos.

### 5.2 Las tres de ruptura (ARQ_B)

- **F4 — Eventos y actores.** Ataca S2: la unidad no es el documento sino el acto; el
  documento pasa a ser una *observación* de eventos.
- **F5 — LLM + reglas + verificación.** El LLM propone estructura y un componente
  determinista la verifica contra evidencia textual citada, con abstención cuando no hay cita.
  El problema que debe resolver es no ser un generador de plausibilidad no auditable.
- **F6 — Doble proceso.** Ataca S4 frontalmente. Dos capas generativas acopladas: la trayectoria
  de estados latentes semi-markoviana sobre un referente semi-observado, y un modelo explícito
  del canal mediático `λ_{m,r}(t) = exp(α_{X_r(t)} + β_m + γ_región + δ_año + ζ·saliencia)`.
  Anclas externas (e-SEIA, SMA, tribunales, Diario Oficial) que fijan tramos de trayectoria sin
  prensa y **por eso identifican** el modelo de observación. Semi-markoviano y no Markov porque
  *«cinco años de silencio no es una brecha en los datos, es una duración en el estado
  latente»* — lo que convierte el problema más difícil de los sistemas previos en un parámetro.

Recomendación de ARQ_B: **F6**, con F4 como capa de emisiones y F5 como disciplina de auditoría.

### 5.3 Qué dice la literatura sobre este espacio (LIT_B)

Tres resultados que condicionan la elección:

1. **No existe una tarea formalizada de «descubrimiento de procesos de largo plazo desde
   texto».** Process mining descubre modelos *dado* un log; timeline summarization produce
   timelines *dado* un tópico; los grafos de conocimiento temporal producen hechos *sin*
   agruparlos. **El paso de «eventos extraídos» a «procesos delimitados» no tiene nombre,
   benchmark ni métrica en ninguna de las ocho literaturas revisadas.**
2. **Object-centric process mining (OCEL) resuelve exactamente el problema conceptual** —un
   evento pertenece a varios «casos» según la perspectiva— **y nadie lo ha aplicado a
   conflictos, movimientos sociales ni política contenciosa.** Es el vacío más aprovechable
   que encontró el comité.
3. **Solo tres tradiciones tratan la delimitación de la unidad como problema evaluable:**
   *case notion discovery* (con estudios de usuario), *event data validity* (con benchmarks
   externos), y *timeline summarization* (con timelines de referencia). Ninguna de las tres es
   una tradición de grafos neuronales. Y —el vacío de fondo— **nadie evalúa si un «caso» está
   bien delimitado**: EJAtlas tiene ~2.100 casos delimitados por humanos sin estudio de
   fiabilidad inter-codificador conocido. *«La unidad de análisis del campo entero es un
   artefacto sin teoría de la medición.»*

**[INF]** Esto tiene una consecuencia estratégica que va más allá de la arquitectura: el
aporte científico disponible más grande no es un sistema mejor, es **poner la delimitación de
la unidad bajo teoría de la medición**. Volveré sobre esto en §7.5.

### 5.4 Arbitraje: F2 queda refutada por su propia condición de refutación

ARQ_A preinscribió honestamente dos condiciones bajo las cuales abandonaría F2. La segunda:

> «Si un pilotaje muestra que cubrir el 90 % de los documentos exige **más de ~600 claves
> curadas**, el piso de anotación de F2 excede el presupuesto de una persona en 4–8 meses. En
> ese caso gano más con F1.»

**[CD] Ejecuté ese pilotaje sobre el corpus completo:**

| Objetivo de cobertura | Claves necesarias |
|---|---:|
| 50 % de los documentos **con** proyecto | 145 |
| 70 % | 515 |
| 80 % | 813 |
| **90 %** | **1.111** |
| 50 % del corpus **completo** (3.742) | 319 |
| 70 % del corpus completo | 1.048 |
| **90 % del corpus completo** | **imposible — techo 79,7 %** |

**[INF] La condición de refutación de ARQ_A se cumple con holgura: 1.111 claves frente a un
presupuesto de ~600, y el 90 % del corpus completo es inalcanzable por construcción**, porque
el 20,3 % sin proyecto nunca recibe clave. Por su propio criterio preinscrito, **F2 no es
viable sobre este corpus**.

**[EV] La otra condición de refutación de ARQ_A no se cumple**, y hay que consignarlo: predecía
que en el estrato 2000–2010 faltaría el nombre de proyecto en más del 50 % de los documentos.
La cobertura real por tramo es 86,2 % (2000–2010), 88,6 % (2011–2017), 76,2 % (2018–2021),
79,2 % (2022–2026). **La cobertura es más alta en el pasado, no más baja.** [INF] Porque el
pasado del corpus está dominado por megaproyectos emblemáticos con nombre propio (HidroAysén,
Pascua Lama) mientras el presente incorpora conflictos difusos. Es una confirmación adicional
de §1.3: lo que determina la falta de proyecto es el **tipo de conflicto**, no la época.

**[REC] Conclusión del arbitraje, con su alcance acotado:** lo que queda refutado es una
columna vertebral basada **exclusivamente en claves curadas de nombre de proyecto**. Con el
presupuesto de ~600 claves que ARQ_A fijó se cubre el **58,0 %** del corpus, y el techo absoluto
del campo es 79,7 %. **No** queda refutada la identidad declarada por claves referenciales de
**tipos múltiples** —proyecto, expediente, territorio, cuenca, instalación, instrumento, díada
contenciosa, organización—, que es justamente lo que un log centrado en objetos propone y de lo
que dependen L1 y L3 de la arquitectura recomendada. Esto no rehabilita a F1: mi §1.2 muestra que la
identidad **emergente por similitud** tiene el problema simétrico (fragmenta o encadena, sin
punto estable). **Ninguna de las dos vías clásicas —clave declarada o cluster emergente— es
suficiente, y esa es exactamente la razón por la que HEBRA y FTD, que son una de cada una,
fallaron en direcciones opuestas.**

---

## 6. La arquitectura que recomiendo construir

**[DT]** No es ninguna de las seis en estado puro. Es una composición por capas cuyo criterio
de orden es: **cada capa debe ser evaluable antes de que la siguiente dependa de ella**. La
llamo **arquitectura centrada en objetos con modelo de observación** (`OCMO`).

```
   L4  Modelo de estados + canal mediático     (F6, solo donde las anclas lo identifican)
   L3  Anclaje externo por record linkage      (e-SEIA / SMA / Tribunales / Diario Oficial)
   L2  Vistas de proceso: institucional y contenciosa, y su desalineación
   L1  Log de eventos centrado en objetos      (OCEL: evento ↔ múltiples objetos tipados)
   L0  Correferencia de actos                  (documento → acto; muchos a muchos)
```

### 6.1 Por qué esta y no otra

- **L0 responde a C4 y a mi §1.1.** Mientras el átomo sea la pieza de prensa, la partición
  resultante es en parte un mapa de la intensidad de cobertura. Es la única capa que no puede
  omitirse ni posponerse.
- **L1 responde a §2.1 —el argumento más fuerte de toda la acusación— y lo hace con un
  formalismo existente.** Un log centrado en objetos **no es una partición**: cada evento se
  vincula a varios objetos tipados (proyecto, expediente, díada de actores, sitio, instrumento)
  y cada objeto induce su propia vista. Las dos particiones cruzadas dejan de ser un problema y
  pasan a ser dos proyecciones del mismo log. Conecta con una literatura (OCEL) con formalismo,
  herramientas y comunidad, lo que hace la contribución citable en vez de idiosincrática.
  **[DT] Pero OCEL es infraestructura representacional, no una solución ontológica:** aporta
  eventos, objetos tipados, relaciones evento-objeto y objeto-objeto, calificadores y atributos
  variables en el tiempo; **no** aporta la pertenencia graduada `μ`, los recubrimientos blandos,
  la subsunción `⊑`, las relaciones procesuales tipadas ni el manejo de incertidumbre sobre la
  correferencia. Todo eso es extensión que hay que **diseñar y validar encima**, y presentarlo
  como resuelto sería la clase de sobreafirmación que este comité está juzgando.
- **L2 convierte el problema en hallazgo.** No se elige entre identidad institucional y
  contenciosa: se computan ambas y **se mide su desalineación**. En Bocamina esa medida es
  1 proceso contencioso frente a ≥5 institucionales; en Dominga es lo inverso —una identidad
  contenciosa clara frente a una institucional fragmentada—. Esa razón es un observable
  sociológico nuevo, no un error a minimizar.
- **L3 es la única respuesta al problema de identificación de §1.1**, y mi §1.4 dice cómo hay
  que hacerlo: **record linkage** contra registros externos (nombre + titular + comuna +
  fecha), no extracción de identificadores del texto, porque la RCA con número aparece en solo
  el 2,4 % de los documentos.
- **L4 se construye al final o no se construye.** Es lo más valioso y lo más riesgoso. Solo es
  identificable donde L3 provee anclas suficientes; en el resto del corpus, no.

### 6.2 Lo que esta arquitectura NO promete

**[INF]** Fuera del subconjunto anclado por L3, **no puede distinguir silencio del proceso de
silencio del medio**, y por tanto no puede emitir latencia, cierre ni reactivación defendibles.
Esto no es una limitación de la arquitectura: es una propiedad del corpus (§1.1) que ninguna
arquitectura elimina. La opción honesta, que ONTOLOGÍA formula mejor que nadie, es **redefinir
el estimando**: declarar que el objeto de inferencia es *la contención mediáticamente visible*
y no la contención. Es un objeto legítimo, bien definido, y responde bien preguntas
sociológicas reales (agenda pública, ciclos de atención, construcción del problema).

### 6.3 Riesgos, sin adornos

| Riesgo | Gravedad | Mitigación |
|---|---|---|
| **L0 no está validada.** La correferencia de actos es un paso inferencial con error propio y hoy mal identificado por falta de `fecha_del_acto` | **Bloqueante** | Extraer `fecha_del_acto` + `es_retrospectivo` antes de todo lo demás. ONTOLOGÍA lo llama «la extracción de mayor retorno marginal del proyecto» y coincido |
| **`llm_accion` tiene cobertura del 100 %**, lo que sugiere que no se permitió el nulo: habría documentos sin acción contenciosa a los que se les asignó una | Alta | Auditoría de falsos positivos sobre 200 documentos antes de usarla como base de eventos. Si está inflada, **todas** las series de intensidad lo están, y de forma no uniforme |
| **`llm_ddo` puede nombrar a la autoridad emisora en vez del titular**, convirtiendo el Estado en un hub | Alta | ONTOLOGÍA lo señala como *«el sesgo más peligroso porque no produce ruido, produce estructura falsa»*. Auditar antes de construir la díada |
| **L3 es cara** y su cobertura es desconocida a priori | Media | Pilotar con 3 casos antes de comprometerse. Si vincula <12 % del corpus, L4 no se construye |
| **Toda la arquitectura hereda las columnas `llm_*`** sin auditar, y sobre texto con pérdida irreversible de codificación (§1.4) | Media | Es el mismo defecto que HEBRA v3 declaró y no corrigió. No repetirlo |

---

## 7. Respuestas al encargo

### 7.1 ¿Qué partes de HEBRA sobreviven?

**Sobrevive el aparato epistémico, no el modelo.** Ninguna pieza que defina el objeto
sobrevive; varias piezas de cómo se trabaja sí, y son valiosas.

1. **La trazabilidad por asignación** (`objeto_original`, `clave_canonica`, `regla_aplicada`,
   `fuente`, `bridge_crossings.csv`). El FISCAL: *«es una propiedad que la mayoría de sistemas
   de clustering no tiene y que hizo posible esta acusación»*. Debe conservarse íntegra.
2. **La abstención explícita como esquema de datos** —«nunca un `null` silencioso»—. Sobrevive
   la forma; **no sobrevive su interpretación**: mi §1.3 muestra que la abstención por falta de
   proyecto es un sesgo de representación sistemático, no prudencia. Debe reportarse siempre
   cruzada por tipo de conflicto, escala territorial y repertorio de acción.
3. **La negativa a coronar un algoritmo comunitario**, sostenida con evidencia propia (pureza
   intra máxima ~68 %, fragilidad de Leiden-CPM a la resolución). HEBRA rechazó por razones
   correctas exactamente la elección que FTD tomó.
4. **La negativa a fusionar automáticamente los puentes que cruzan subhilos**: tratar una
   discrepancia como señal de revisión y no como error a corregir en silencio.
5. **La multipertenencia de v2**, que se activa con datos reales. Es **el único mecanismo, en
   cualquiera de los dos sistemas, que escapa a la restricción de partición**. Sobrevive
   intacto y es más importante de lo que sus autores creyeron: es el germen de L1.
6. **El benchmark fuera de muestra con resultado 0 % y su lectura**, distinguiendo
   subgeneralización de fragmentación y de sobreagregación, y reportando el fracaso como
   fracaso.
7. **La verificación por hash de que v2 no fue modificado.**

### 7.2 ¿Qué partes de FTD sobreviven?

**Sobrevive el programa y la disciplina de falsación; no sobrevive la operacionalización.**

1. **El cambio declarado de unidad analítica** —del tópico-vocabulario al proceso-continuidad—
   **como programa.** No refutado, no evaluado. Sigue siendo la apuesta correcta.
2. **La formulación explícita de H0 y de seis preguntas falsables.** HEBRA no tiene equivalente;
   ninguna de las seis está mal planteada. Deben reutilizarse.
3. **La tipificación de la evidencia en canales** (`firma(d) = {embedding, fecha, entidades,
   lugares, acciones, objetos, familia}`) con obligación de span textual y prohibición de
   relleno generativo. **El defecto no es distinguir canales: es sumarlos.** Distinguirlos es
   correcto y es precisamente lo que L1 necesita como insumo.
4. **La regla de veto por incompatibilidad fuerte** —ningún puntaje autoriza un enlace si
   territorios y actores son mutuamente excluyentes—. Es la única regla **no compensatoria**
   presente en cualquiera de los dos sistemas, y va en la dirección correcta.
5. **La estabilidad demostrada bajo perturbaciones reales** (semillas + *edge-drop* 5 %, ARI
   0,868–0,986) con interpretación acotada. Comparada con el ARI = 1 inválido de RollingBERT o
   el ARI 0,05 del DSU de HEBRA, es el único componente con estabilidad honestamente medida de
   todo el material.
6. **El rechazo del gate BERTopic pese a mejorar las métricas internas**, por dejar de ser
   descubrimiento independiente. Es una renuncia costosa por una razón correcta.
7. **La documentación de la propia evidencia negativa** — FTD acusó a T0092 antes que nadie.
8. **La lista de componentes pospuestos con condición de reingreso**: es preinscripción, y el
   FISCAL no encontró cómo atacarla.

### 7.3 ¿Qué debe descartarse?

**Del objeto:**
1. **El subhilo como clase de equivalencia de un nombre.** No es corregible por normalización:
   la relación «mismo proceso» no es monótona respecto de la cadena, y mi §1.2 muestra que
   entre fragmentar (1.409 grupos, 76 % unitarios) y sobreagregar (575 grupos, `ventanas i` con
   379 documentos) se mueve el 65,7 % del corpus sin punto estable.
2. **El macrohilo como clausura transitiva de una similitud** (ARI 0,05 bajo *edge-drop* del
   10 %, según la evidencia que el propio diseño de HEBRA cita).
3. **La trayectoria como comunidad de modularidad.** Su granularidad la fija el límite de
   resolución del grafo, no el objeto social: Bocamina colapsa en una clase donde hay ≥5
   procesos.
4. **La abstención definida sobre el grafo** (soporte < 5 vecinos). Mide densidad de cobertura
   de prensa, no indeterminación del texto, e invierte la definición correcta.
5. **La suma ponderada de canales `S(i,j)`**, que hace sustituibles evidencias de tipos
   ontológicos distintos y vuelve estructuralmente esperable una agregación de campo temático
   como T0092.
6. **El codebook de cuatro categorías** y su categoría `relacionado` = territorio ∪ política ∪
   campo.
7. **La regla que convierte territorio en proyecto y de ahí en unidad procesual**, y la
   supresión en v3 de la salvaguarda de tipo que v2 tenía (la ENL es hoy macrohilo y subhilo
   hermano de un contrato específico).

**Del aparato de evaluación:**
8. **ARI, NMI, pureza y V-measure como métricas del objeto.** No están definidas sobre
   recubrimientos blandos. La comparación HEBRA-vs-FTD por ARI (0,00–0,14) no era un resultado
   débil: era un resultado sobre un objeto equivocado.
9. **Cualquier afirmación sobre latencia, reactivación, intensidad o cierre computada sobre
   este corpus sin modelo de cobertura** (§1.1). Esto incluye la descripción de T0092 como
   trayectoria de 14 años.
10. **La comparación de kappas entre instrumentos distintos**, ya retirada por el informe de
    cierre y que debe permanecer retirada.

**De la agenda:**
11. **La pregunta «HEBRA o FTD».** Es la pregunta equivocada, y el propio informe de cierre lo
    había intuido sin extraer la consecuencia. Con dos particiones cruzadas, dos sistemas con
    criterios de identidad distintos no son rivales: son **dos proyecciones** que un log
    centrado en objetos produce sin conflicto.
12. **La pregunta P1** («¿Bocamina I y II son el mismo proceso?») como pregunta empírica
    pendiente. Son un proceso contencioso y cinco institucionales; la disputa entre
    adjudicadores era la firma de la insuficiencia estructural, no un desacuerdo de hecho.

### 7.4 ¿Qué arquitectura recomendaría construir hoy?

`OCMO` (§6): **L0** correferencia de actos → **L1** log de eventos centrado en objetos →
**L2** vistas institucional y contenciosa con su desalineación medida → **L3** anclaje externo
por *record linkage* → **L4** modelo de estados con canal mediático, solo donde L3 lo
identifique.

**[DT] Justificación en una frase:** es la única composición que representa el objeto que el
FISCAL demostró que HEBRA y FTD no pueden representar (dos identidades cruzadas), que responde
al problema de identificación que yo demostré empíricamente (§1.1), y que se apoya en un
formalismo existente y citable (OCEL) cuya aplicación a política contenciosa es un vacío
documentado de la literatura.

**Condición de refutación de mi propia recomendación**, preinscrita para no repetir el pecado
que el comité está juzgando. La correferencia es una tarea de **agrupamiento de menciones**, no
de clasificación con categorías fijas: un κ de Cohen único no es la métrica apropiada y el
criterio se descompone por componente.

| Componente de L0 | Métrica | Puerta |
|---|---|---:|
| Detección de menciones de acto | precisión / recall / F1 | F1 ≥ 0,75 |
| Atributos del acto (tipo, actores) | κ de Cohen o α de Krippendorff | α ≥ 0,67 |
| Correferencia entre menciones | B³ / CEAF / LEA / **CoNLL F1** | CoNLL F1 ≥ 0,65 |
| Fecha del acto | exactitud con tolerancia (±3 / ±7 / ±30 días) | ≥ 0,80 a ±7 días |
| Retrospectividad | F1 o κ | F1 ≥ 0,70 |

**Si las puertas de detección y correferencia no se alcanzan, la capa de actos no es medible con
prensa en español y la arquitectura debe replegarse al documento como átomo**, aceptando
explícitamente que el estimando pasa a ser la cobertura y no la contención.

### 7.5 ¿Cuál sería el programa de investigación para los próximos 2–3 años?

**[DT] La reorientación de fondo.** El aporte científico más grande que este material permite
**no es un sistema mejor**. Es que LIT_B documentó un vacío estructural: *«la unidad de
análisis del campo entero es un artefacto sin teoría de la medición»*, y este proyecto tiene
justo lo que hace falta para atacarlo —un corpus acotado, cuatro casos densamente conocidos,
dos sistemas rivales ya construidos con criterios de identidad opuestos, y un historial de
validación ciega documentado—. **La contribución disponible es poner la delimitación de la
unidad bajo teoría de la medición, y usar Chile como el caso donde se demuestra.** Es coherente
con el pivote acordado con Cristian Navarrete: la pregunta es sociológica y general, Chile es
el caso.

**Fase 0 — Auditoría del insumo (3 meses). Ninguna arquitectura antes de esto.**
Reparar la doble codificación y congelar el corpus con identificadores estables; auditar la
**selección** sobre la base candidata de 3.909 —no sobre este CSV, donde los negativos ya no
están— con 100 positivos y 100 excluidos, estratificados por periodo, tipo de medio y sector;
normalizar el campo multivaluado de acción contenciosa (~1.800 strings, 36,2 % de celdas con
más de una acción); auditar `llm_ddo` (¿autoridad emisora o titular?); extraer `fecha_del_acto` +
`es_retrospectivo` + `desfase_declarado`; construir diccionarios de alias de actores,
proyectos y sitios sobre las ~300 entidades más frecuentes; y **conseguir un denominador externo de cobertura**
—archivos históricos de medios, Nexis/Factiva, conteos anuales de publicación por medio, GDELT o
muestras retrospectivas manuales—. **[DT] Un modelo de cobertura no puede estimarse con el
propio corpus sesgado**: si no hay denominador externo, no se estima cobertura y se declara el
estimando como *contención mediáticamente visible*. *Producto publicable propio: una nota metodológica
sobre sesgo de recuperación en corpus de prensa construidos por scraping de índices — §1.1 ya
es el resultado.*

**Fase 1 — L0 + L1 y su validación (6 meses).**
Correferencia de actos con protocolo de anotación humana real (no acuerdo IA-IA); log centrado
en objetos; y **el estudio de fiabilidad de delimitación de casos que la literatura no tiene**.
*Producto: el paper metodológico central. Es aquí donde está la contribución.*

**Fase 2 — L2 y el hallazgo sociológico (6–9 meses).**
Las dos vistas de identidad y la medición sistemática de su desalineación en los cuatro casos y
en el resto del corpus. La razón «identidades institucionales por conflicto contencioso» es un
observable nuevo: 5:1 en Bocamina, invertido en Dominga. *Producto: el paper sociológico —
cómo la institucionalidad ambiental chilena fragmenta o unifica las disputas, y qué determina
la dirección.*

**Fase 3 — L3 y L4 (6 meses, condicional).**
*Record linkage* contra e-SEIA/SMA/tribunales. **Puerta explícita:** si las anclas vinculan
menos del 12 % del corpus, L4 no se construye y el programa cierra en Fase 2 con un resultado
completo. Si lo superan, el modelo de estados con canal mediático es la tesis.

**Fase 4 — Escritura y replicación (3–6 meses).**
Con el aparato probatorio de `subagentes/EXPERIMENTAL_diseno.md`, cuyos nueve criterios de
fracaso preinscritos deben firmarse **antes** de la primera corrida. Entre ellos, el que este
comité considera más importante y que ningún trabajo previo del proyecto tenía:

> **F1 — Empate con un baseline trivial.** Si el sistema no supera por un margen con IC95%
> disjunto al agrupamiento por nombre de proyecto y por territorio-ventana, *«el paper se
> reescribe como resultado negativo: la reconstrucción de procesos en este corpus es reducible
> a normalización de nombres de proyecto. Título y abstract lo dicen.»*

---

## 8. Qué respondería si me preguntaran «¿sobrevivió algo?»

**[INF]** Sí, y lo que sobrevivió tiene más valor científico por haber sido atacado.

Ninguno de los dos **objetos** sobrevive: ni el subhilo, ni el macrohilo, ni la trayectoria.
Los tres son estructuras estrictamente menos expresivas que el fenómeno, y su fracaso era
demostrable *a priori*, sin datos, desde una distinción que el propio proyecto había escrito
en su informe de cierre sin extraer la consecuencia.

Lo que sobrevive es el **método de trabajo**: la trazabilidad por asignación de HEBRA, la
falsación preinscrita de FTD, el sellado por hash, la detección de la propia contaminación, la
identificación de los vectores de fuga, la retirada pública de afirmaciones circulares. Es
raro encontrar eso, y es lo que hizo posible que este comité pudiera acusar con precisión en
vez de con impresiones. **Un proyecto que documenta bien sus errores es un proyecto del que se
puede aprender; los dos sistemas fallaron, pero fallaron de forma legible.**

Y sobrevive una cosa más, que es la más importante: la intuición de que **el problema es
ontológico y no algorítmico**. El informe de cierre la formuló y se detuvo justo antes de la
consecuencia. La consecuencia es que la clase entera de modelos evaluada hasta ahora
—particiones de documentos— es insuficiente por razones estructurales, y que el camino no pasa
por elegir mejor dentro de esa clase sino por salir de ella.

**[DT] Jerarquía de afirmaciones que rige el proyecto de aquí en adelante.** Sirve para no
volver a confundir teoría, arquitectura y evidencia:

| Estatus | Afirmación |
|---|---|
| **Razonablemente establecido** | Una única partición documental es insuficiente para representar a la vez las identidades institucional y contenciosa |
| **Hipótesis representacional fuerte** | Un log centrado en objetos con múltiples vistas las representa mejor |
| **Hipótesis empírica no probada** | Los actos, objetos y relaciones necesarios pueden extraerse con fiabilidad suficiente de este corpus |
| **Hipótesis causal más exigente** | Un modelo mediático más anclas institucionales permite inferir estados latentes del conflicto |

Solo la primera está cerca de estar demostrada. Las otras tres deben probarse en ese orden, y el
siguiente producto del proyecto no es otro informe conceptual sino el protocolo de anotación
piloto (`PROTOCOLO_ANOTACION_PILOTO.md`).

---

## 9. Adenda — revisión bibliográfica de eventos y narrativa (LIT_A, entregada después)

El séptimo agente cerró tras la redacción de §1–§8. Su informe completo está en
`subagentes/LIT_A_eventos_narrativa.md` (~16 búsquedas, 6 fetches, con marcado explícito
`[VERIF]` / `[MEM]` / `[DUDA]` y una sección de 12 puntos no verificados). **Cuatro de sus
hallazgos modifican lo escrito arriba; el resto lo confirma.**

### 9.1 [MODIFICA §7.5] Existe un gold standard público de agrupamiento de noticias por historia, con componente en español

**[EV]** Miranda et al., *Multilingual Clustering of Streaming News*, EMNLP 2018
(https://aclanthology.org/D18-1483/). Dataset de noticias en inglés, español y alemán
etiquetadas **por historia**, y benchmark de facto de la subárea (reutilizado por Linger &
Hajaiej 2020 y por arXiv:2204.13418). **[EV, con reserva del propio agente]** las cifras
33.807 / 20.803 / 13.004 provienen de literatura derivada y deben reconfirmarse contra el
original antes de citarse.

**[REC]** Es el recurso más aprovechable de toda la revisión: permite **calibración externa**
de la capa L0/L1 sobre datos en español con etiqueta humana, antes de tocar el corpus chileno.
No resuelve el nivel de proceso largo —etiqueta historias, no procesos de 10 años— pero da
algo que el proyecto no tenía: un punto de comparación con verdad humana fuera del propio
corpus. Debe entrar en la Fase 1.

### 9.2 [MODIFICA §7.5 y el diseño experimental] La evaluación puede ser mucho más barata de lo previsto

**[EV]** La métrica instanciable de *timeline summarization* es **date-selection F1**: se
anotan **10–20 hitos por caso** y se mide si el sistema los encuentra. No requiere anotar
3.742 documentos ni cientos de pares.

**[REC]** Con cuatro casos densamente conocidos, eso son 40–80 anotaciones de hito — al alcance
de una persona en días, no semanas. Es una vía de evaluación que ni HEBRA ni FTD consideraron y
que evalúa directamente lo que interesa (¿reconstruye la secuencia?) en vez de lo que era
cómodo (¿coincide en pares?). Complementar con **bootstrap paramétrico contra modelo nulo**
(tradición de validación de tipologías en *sequence analysis*) y con validación por constructo
externo.

**[EV]** Además, sobre fiabilidad: Schroeder & Wood-Doughty (arXiv:2410.23186) muestran que la
práctica estándar **sobreestima** la fiabilidad de LDA, y reportan ω de McDonald = 0,567 con
100 tópicos, calificado como «pobre». **[REC]** El **test-retest sobre semillas y submuestras
es la evaluación más defendible disponible sin gold standard**, y con ~140 documentos por año
el argumento aplica con más fuerza aquí que en los corpus de ese paper.

### 9.3 [REFUERZA §6.1] La capa de actos tiene un precedente formal de quince años

**[EV]** Franzosi (*Quantitative Narrative Analysis*) codifica narrativa como *story grammars*
sujeto-verbo-objeto, aplicadas literalmente a huelgas y motines; Sudhahar, Franzosi et al.
(JMLR W&CP 17, 2011) automatizaron su población con NLP.

**[INF]** Las columnas del corpus —`llm_demandant_actor`, `llm_demanded_actor`,
`llm_contentious_action_type`— **son, formalmente, una story grammar de Franzosi poblada por
LLM**. Esto es relevante en dos direcciones: legitima la capa L0/L1 (no es una invención
exótica, es una tradición sociológica con cuarenta años) y **traslada la crítica**: el cuello
de botella histórico de QNA fue el coste de codificación, y la apuesta implícita del pipeline
con LLM es absorber ese coste. Esa apuesta es exactamente lo que la auditoría de Fase 0 debe
poner a prueba.

**[EV]** LIT_A añade que la desconexión es sistemática: *«las literaturas que tienen actores
—Franzosi, Bearman & Stovel, Greimas— no tienen evaluación automática; las que tienen
evaluación automática no tienen actores. Nadie ha construido una métrica de calidad de
reconstrucción que sea sensible a quién hace qué a quién.»* Es un segundo vacío ocupable,
consistente con el que reportó LIT_B.

### 9.4 [MODIFICA §7.5] Con cinco casos conocidos, el problema es *tracking*, no *detection*

**[INF de LIT_A]** Detectar procesos desconocidos y seguir procesos conocidos son tareas
distintas, y la segunda es mucho más fácil y está mejor entendida. Dado que hay cinco casos
reservados, buena parte del valor puede obtenerse formulando el problema como seguimiento.

**[DT] Lo acepto con una restricción fuerte, porque choca con una regla que el proyecto ya
tenía y que era correcta:** el dossier de FTD prohíbe expresamente usar los casos conocidos
como reglas, semillas o anclas de descubrimiento. La formulación admisible es tratar
*tracking* y *detection* como **dos tareas evaluadas por separado**, no sustituir una por otra:
el seguimiento se evalúa sobre los casos conocidos, el descubrimiento sobre el resto del
corpus, y **jamás se entrena o calibra el segundo con los primeros**.

### 9.5 [CONFIRMA §2 y §7.3] Cuatro confirmaciones que no cambian nada pero cierran huecos

1. **BERTopic dinámico no modela evolución**: construye tópicos globales ignorando el tiempo y
   estima *post hoc* las importancias por *slice*; los tópicos no nacen, no se dividen ni
   mueren, y asigna **una sola etiqueta por documento** — fatal para una nota que cubre fallo
   judicial, protesta e inversión a la vez. Confirma por qué ningún tracker temático podía
   encontrar el nivel intermedio.
2. **La reactivación tras silencio rompe las cuatro familias**: TDT cierra tópicos, el
   clustering de *streams* cierra por ventana, los DTM asumen continuidad suave, TLS asume
   periodo acotado. Es un punto de falla **estructural** del campo, no de ajuste — lo que
   convierte el tratamiento explícito de la latencia en contribución y no en detalle.
3. **En correferencia de eventos, el rendimiento viene del solape de lemas**; discurso,
   correferencia de entidades y desambiguación suman ~1 punto BLANC. **[REC]** Con nombres tan
   distintivos como «Dominga» o «Alto Maipo», un *baseline* de entidad + lema captura casi todo
   lo disponible: **no invertir esfuerzo de investigación en L0 más allá de eso**; el esfuerzo
   va a `fecha_del_acto`, no al modelo de correferencia.
4. **ECB+ no tiene distancia temporal larga y no es español**: referirse en 2021 a un hecho de
   2011 no está en ningún benchmark verificado. Y **IberLEF no ha producido en ~7 años ninguna
   tarea de detección de eventos, storylines, timelines o correferencia de eventos en español**
   (verificado como «no encontrado», no como «no existe»; lo más próximo es DA-VINCIS 2023,
   que es clasificación de incidentes en redes). Vacío ocupable por un trabajo sobre prensa
   chilena.

### 9.6 [ADVERTENCIA que refuerza D3] La circularidad del LLM como juez

**[EV]** *LLM-as-a-judge* es la tendencia dominante en 2025, pero la mejor cifra que LIT_A pudo
verificar es r ≈ 0,65 contra una métrica matemática, **no contra humanos**; y el ICC > 0,92 que
suele citarse mide **consistencia entre modelos, no validez**.

**[INF]** Esto agrava el problema que el informe de cierre ya había identificado y renombrado
correctamente (todos sus κ son acuerdos IA–IA). Hay una circularidad adicional que nadie había
enunciado: **el mismo tipo de modelo que extrajo los atributos del corpus sería el que juzga la
estructura construida sobre esos atributos**. **[REC]** Ningún acuerdo IA–IA puede sostener
una afirmación de validez de constructo en este proyecto. La anotación humana de los 40–80
hitos de §9.2 es el mínimo irreductible, y es barata.

### 9.7 Oportunidad concreta, no bibliográfica

**[EV]** RollingLDA —uno de los baselines temporales del proyecto— es de **Jonas Rieger**
(paquete R `rollinglda`; Rieger & Lange, *Dynamic change detection in topics based on rolling
LDAs*), que es el coautor del paper alemán en curso. **[REC]** Hay una vía directa para
discutir con él el punto 9.5.2 —que la reactivación tras silencio rompe estructuralmente a los
DTM, incluido el suyo— y eso es exactamente el tipo de conversación de la que sale una
contribución conjunta, no un uso de su software como línea base.

# Ontología operacional de procesos socioambientales

**Corpus de referencia:** 3.742 noticias de prensa chilena, 2000–2026, conflictos socioambientales de la transición energética.
**Fecha:** 2026-07-24
**Estatus:** propuesta ontológica independiente (no evalúa sistemas existentes, no propone arquitectura).

---

## 0. Cinco axiomas que rigen todo lo que sigue

Estos axiomas no son adorno: cada ficha posterior los aplica y ninguna definición puede violarlos.

**A1 — El documento es evidencia, no unidad.**
La noticia es el instrumento de observación, no el objeto observado. Un mismo acto (un fallo de la Corte Suprema) genera 15 documentos; un mismo documento (un balance de fin de año) reporta 8 actos de 5 procesos distintos. Toda ontología que tome el documento como átomo confunde la tasa de cobertura con la tasa de acontecimiento. Este es, a mi juicio, el error fundacional del campo: se hereda del pipeline (un documento = una fila = una etiqueta) y luego se teoriza como si fuera una decisión sociológica.

**A2 — La identidad es relacional y paramétrica, no una propiedad del objeto.**
No existe "el proceso" en abstracto. Existe *proceso-bajo-una-relación-de-identidad*. Hay al menos dos relaciones no coincidentes (institucional y contenciosa) y la ontología no elige una: las declara ambas y trata su desalineación como hallazgo, no como ruido (§ ficha 11).

**A3 — Los procesos cubren, no particionan.**
El objeto formal no es una partición de documentos en clases disjuntas. Es un **hipergrafo con recubrimiento blando y orden parcial** sobre un grafo de eventos (§ ficha 4). Solapamiento, anidamiento, bifurcación y fusión son propiedades del fenómeno, no anomalías del método.

**A4 — La ausencia no es evidencia: lógica trivalente obligatoria.**
Ningún predicado sobre intervalos sin eventos puede ser binario. Todo estado admite el valor `indeterminado`, y ese valor es un resultado, no una falla (§ fichas 15 y 18).

**A5 — Todo predicado declara su unidad de análisis.**
Está prohibido predicar "latente", "cerrado" o "fragmentado" sin decir *de qué*. La mayoría de los errores del campo son errores de tipo: se aplica un predicado de intervalo a un documento, un predicado de díada a un territorio, un predicado de expediente a un proyecto.

**Notación de campos.** `doc.fecha` (ISO, fecha de publicación), `doc.medio`, `doc.texto`, `doc.titular`, `doc.emb` (embedding), `doc.bt` (BERTopic), `doc.llm_proyecto` (79,7% no vacío), `doc.llm_lugar` (98,5%), `doc.llm_lugar_tipo`, `doc.llm_dte` / `doc.llm_dte_tipo` (demandante), `doc.llm_ddo` / `doc.llm_ddo_tipo` (demandado), `doc.llm_accion` (100%), `doc.geo_comuna` / `doc.geo_prov` / `doc.geo_reg`.
Objetos derivados: `ACTO`, `EVENTO`, `EPISODIO`, `PROCESO`, `MACROPROCESO`, `EXPEDIENTE*` (con asterisco: siempre inferido), `SITIO`, `INSTRUMENTO`.

---

## 1. UNIDAD MÍNIMA

**1. Definición conceptual.**
La unidad mínima de la ontología es el **acto contencioso datado**: una intervención singular, atribuible a un agente identificable, fechada, que se dirige a un objeto en disputa y que altera —o pretende alterar— el estado de la disputa. No es el documento, no es la oración, no es el tópico. Es el acto en el sentido weberiano-relacional: acción orientada a otro, con contenido de pretensión.
La razón de que la unidad mínima sea el acto y no el documento es sociológica antes que técnica: la unidad de un proceso social es la acción, y la prensa es un observador externo con tasa de muestreo variable. Si la unidad es el documento, la variable dependiente de todo el sistema pasa a ser *la atención mediática*, no la contención.

**2. Unidad de análisis.**
Dos niveles, y hay que ser brutal con la distinción:
- `MENCIÓN` = par ⟨documento, acto referido en él⟩. Es lo único directamente observable. Un documento produce 1..n menciones.
- `ACTO` = clase de equivalencia de menciones bajo una relación de correferencia. Es la unidad mínima propiamente tal.
La relación documento→acto es **muchos-a-muchos**. Cualquier esquema que la trate como uno-a-uno es incorrecto de tipo, no sólo impreciso.

**3. Regla operacional.**
Clave de correferencia de menciones: `K = ⟨norm(llm_accion), norm(llm_dte), norm(llm_ddo), cluster(llm_lugar), ventana_fecha⟩`.
- `ventana_fecha`: dos menciones son del mismo acto si |Δfecha_publicación| ≤ 7 días (cobertura sincrónica) **o** si el texto data explícitamente el acto en la misma fecha (extracción de fecha del acto, distinta de la de publicación).
- `norm(actor)`: normalización por diccionario de alias (Enel/Endesa/Enel Generación; Andes Iron/Dominga; SMA/Superintendencia del Medio Ambiente).
- Similitud de respaldo: `cos(emb_i, emb_j) ≥ 0,88` dentro de la ventana, como desempate cuando falta un campo.
- Umbral de aceptación: se funden si coinciden ≥3 de los 4 componentes categóricos y la ventana se cumple.

**4. Condición de falsación.**
Auditoría manual de 150 clases de acto. Si en >15% de las clases hay menciones que describen actos demostrablemente distintos (p. ej. la presentación de un recurso y su admisibilidad, colapsadas), la clave es demasiado gruesa y hay que incorporar un discriminante de sub-tipo de acción. Simétricamente: si >20% de los actos reales quedan divididos en ≥2 clases por variación léxica del actor, la normalización es insuficiente y la unidad mínima está sobre-fragmentada. Falsación fuerte de la elección misma de unidad: si al reconstruir series por acto y por documento las curvas temporales resultan indistinguibles (correlación de conteos mensuales > 0,95 en todos los casos), entonces la distinción acto/documento no rinde y el costo de mantenerla no se justifica.

**5. Implementabilidad.**
Computable con lo disponible, con una carencia grave y una menor.
- *Grave*: no existe **fecha del acto**, sólo fecha de publicación. Sin ella, los retrospectivos y los reportajes de aniversario inyectan actos antiguos con fecha nueva, y toda medición de latencia/reactivación se contamina. Falta: una extracción LLM adicional `fecha_del_acto` + `es_retrospectivo` (booleano) + `desfase_declarado`. Es la extracción de mayor retorno marginal de todo el proyecto.
- *Menor*: no existe diccionario de alias de actores ni de proyectos. Hay que construirlo (semi-automático: clustering de strings + revisión sobre las ~300 entidades más frecuentes, que cubrirán la mayor parte de la masa).

---

## 2. EVENTO

**1. Definición conceptual.**
Un **evento** es un acto contencioso que produce un cambio de estado en la disputa: modifica el conjunto de pretensiones vigentes, el conjunto de vehículos institucionales abiertos, o el estado material del objeto en disputa. Distingo evento de *acto comunicativo derivado*: la columna de opinión, el análisis, la declaración reactiva de un tercero no son eventos, son observaciones sobre eventos. La distinción importa porque la prensa produce masivamente el segundo tipo y su volumen es la principal fuente de inflación de intensidad.

**2. Unidad de análisis.**
El `ACTO` (clase de menciones). El predicado "es evento" se aplica al acto, jamás al documento: un mismo documento puede reportar un evento y comentar otros tres.

**3. Regla operacional.**
`ACTO` es `EVENTO` si (i) su `llm_accion` pertenece a la clase performativa `P` = {recurso judicial, aprobación ambiental, rechazo, sanción, consulta indígena, protesta, acuerdo, cierre, paralización, adjudicación, decreto/ley} y (ii) tiene agente identificable (`llm_dte` o `llm_ddo` no vacío o institución nombrada) y (iii) tiene fecha imputable.
Actos con `llm_accion` fuera de `P`, o cuyo agente es el propio medio, se registran como `COMENTARIO` y se adjuntan al evento más próximo del mismo objeto (ventana ±14 días) sin generar nodo. Si no hay evento próximo, quedan como `COMENTARIO_HUÉRFANO` (informativo: mide atención sin acontecimiento).

**4. Condición de falsación.**
Si >30% de los documentos no generan ningún evento y sin embargo la lectura cualitativa muestra que marcan giros reales de la disputa (p. ej. una entrevista donde una empresa anuncia por primera vez que retirará el proyecto), entonces el criterio de performatividad excluye cambios de estado genuinos y debe ampliarse con una clase "anuncio/compromiso público". Segunda falsación: si `COMENTARIO_HUÉRFANO` se concentra sistemáticamente en un caso (p. ej. Quintero), el caso tiene una dinámica de contención discursiva que mi criterio no captura.

**5. Implementabilidad.**
Directamente computable: `llm_accion` está al 100%. El riesgo es que `llm_accion` fue extraída *forzando* una categoría contenciosa en todo documento (100% de cobertura en un corpus de prensa es sospechoso: implica que ningún documento fue clasificado como "sin acción contenciosa identificable"). Se necesita: re-extracción con opción de nulo explícito, o al menos una estimación de la tasa de falsos positivos sobre 200 documentos. Sin eso, la clase `P` tiene precisión desconocida y el conteo de eventos está inflado por construcción.

---

## 3. EPISODIO

**1. Definición conceptual.**
Un **episodio** es una secuencia temporalmente densa de eventos que comparten objeto en disputa y al menos una parte, y que los participantes y observadores tratan como una coyuntura única: tiene un desencadenante, un pico y una resolución provisoria. El episodio es la unidad de la *coyuntura*: es donde se juega la escalada. No es un cluster estadístico de documentos; es un tramo con forma narrativa (apertura–tensión–desenlace parcial).

**2. Unidad de análisis.**
`SECUENCIA` = intervalo ⟨t_inicio, t_fin⟩ con su conjunto de eventos, *interno a un proceso candidato*. Punto brutal: el episodio no es definible sobre el corpus completo. Detectar "bursts" en la serie global del corpus produce episodios que mezclan Dominga con el litio porque coincidieron en el tiempo. El episodio es un predicado de segundo orden: presupone un proceso ya delimitado. Cualquier pipeline que detecte episodios *antes* de delimitar procesos comete un error de orden.

**3. Regla operacional.**
Dentro de un proceso candidato `p`:
- Ordenar sus eventos por fecha. Cortar donde el gap entre eventos consecutivos supere `g_p = max(45 días, 3 × mediana_gap(p))`.
- Un tramo es episodio si contiene ≥3 eventos **o** ≥1 evento de tipo terminal/decisorio (rechazo, aprobación, fallo, sanción, cierre).
- Coherencia: el tramo debe compartir ≥1 actor normalizado y su objeto en disputa debe ser único (si el tramo contiene dos objetos, se divide).
- Intensidad relativa: se registra `n_documentos/n_eventos` como *densidad de cobertura* del episodio, que se reporta pero **no** se usa para definirlo (evita que el episodio sea un artefacto de atención).

**4. Condición de falsación.**
Si la cobertura de un solo acto institucional se parte en dos episodios (fallo el día 1, análisis y reacciones el día 40, con gap artificial por vacaciones de la prensa), `g_p` es demasiado corto. Si un episodio absorbe dos frentes distintos que corren en paralelo (Comité de Ministros y Tribunal Ambiental resolviendo la misma semana), el predicado de coherencia por actor es insuficiente y hay que separar por vehículo institucional: en ese caso el episodio debe redefinirse como *episodio-por-vehículo*, y aceptar episodios simultáneos y solapados dentro de un mismo proceso. Esta segunda falsación la considero probable en Dominga, y mi ontología ya la anticipa permitiendo episodios solapados (no exijo que los episodios de un proceso sean disjuntos).

**5. Implementabilidad.**
Computable. Requiere haber resuelto proceso primero (dependencia de orden) y fecha del acto (ficha 1). Sin fecha del acto, los gaps están sesgados y `g_p` mide ritmo de publicación.

---

## 4. PROCESO

**1. Definición conceptual.**
Un **proceso** es una trayectoria de episodios encadenados por una relación de identidad explícita, con un objeto en disputa que se mantiene reconocible a través del cambio de vehículos, actores y coyunturas. El proceso es una entidad histórica, no una categoría: tiene origen (el momento en que un objeto se vuelve disputable), tiene forma (secuencia de episodios y estados) y puede tener término. No tiene esencia temática: dos procesos pueden hablar del mismo tema y ser distintos, y un proceso puede cambiar de tema (de "impacto ambiental" a "legalidad del procedimiento") sin dejar de ser el mismo.

**2. Unidad de análisis.**
Un **subgrafo del grafo de eventos**, bajo una relación de identidad `R` declarada. No es un conjunto de documentos. No es un cluster de embeddings. Los documentos son atributos derivados: `docs(p) = {d : d contiene mención de algún evento de p}`, y este conjunto **puede intersectar** el de otro proceso.

**3. Regla operacional.**
Sea `G = (V, E)` con `V` = eventos. Aristas ponderadas por señales de vínculo:
- `w_proy`: mismo `llm_proyecto` normalizado (peso alto, 0,45).
- `w_exp`: mismo `EXPEDIENTE*` inferido (0,30) — ver ficha 10.
- `w_par`: misma díada de actores normalizada o solapamiento de coalición ≥0,5 (0,25).
- `w_sitio`: mismo `SITIO` al nivel más fino disponible (0,15); mismo sitio sólo a nivel comuna/región: 0,05 (deliberadamente bajo: el territorio agrega en exceso).
- `w_sem`: `cos(emb)` ≥ 0,85 entre los documentos-testigo (0,10, sólo como respaldo).
- `w_temp`: penalización por distancia temporal, factor `exp(-Δmeses/24)` aplicado a `w_par` y `w_sitio` pero **no** a `w_proy` ni `w_exp` (la identidad institucional no decae con el tiempo; la contigüidad situacional sí).
Arista si `Σw ≥ 0,50`. `PROCESO` = componente conexa bajo la relación elegida, con poda: si la componente supera el 8% de los eventos del corpus, se declara sospechosa de sobreagregación y se somete a la prueba de la ficha 17 antes de aceptarse.

**El objeto formal.** El conjunto de procesos **no es una partición**. Es:

> `H = (V, P, ⊑, T, μ)` donde `V` son eventos, `P ⊆ 2^V` es un **recubrimiento** (⋃P = V, con intersecciones no vacías permitidas), `⊑` es un **orden parcial** de subsunción (proceso ⊑ macroproceso, subproceso ⊑ proceso), `T` es un conjunto de **aristas tipadas entre procesos** con tipos {sucesión, bifurcación, fusión, subsunción, interferencia}, y `μ: V × P → [0,1]` es una **función de pertenencia graduada** (recubrimiento blando).

Es decir: un hipergrafo blando y jerarquizado, con relaciones inter-hiperaristas. Lo llamo **retícula de procesos** para abreviar.

**Qué se pierde al particionar documentos.** Tres cosas, y ninguna es menor:
(a) *Las aristas tipadas*. Una partición no puede expresar que el proceso "Fundición Ventanas" y el proceso "Ventanas II" interfieren sin ser el mismo; ni que Dominga se bifurcó en cinco vehículos y volvió a fusionar en el Comité de Ministros. La bifurcación y la fusión son exactamente lo que una partición borra.
(b) *La multipertenencia genuina*. El documento sobre la intoxicación masiva de Quintero pertenece a la crisis de la bahía, a la Fundición y a Ventanas II. Asignarlo a uno es un error forzado por el formato.
(c) *La posibilidad de enunciar el desalineamiento institucional/contencioso*. Con una partición hay que elegir una de las dos identidades; la retícula permite tener ambas y medir su discrepancia, que es el hallazgo sociológico (§ ficha 11).
Corolario metodológico incómodo: si el objeto no es una partición, **las métricas de partición no aplican**. ARI, NMI, pureza y V-measure están mal definidas sobre recubrimientos blandos. Quien evalúe con ARI está evaluando otro objeto.

**4. Condición de falsación.**
Tres falsaciones concretas:
- *Componente gigante*: si bajo la relación contenciosa emerge una componente que cubre >25% de los eventos y atraviesa regiones y décadas, la relación es demasiado permisiva (probable culpable: el Estado como `llm_ddo` universal). Observable en la distribución de tamaños de componente.
- *Polvo*: si >40% de los eventos quedan en componentes de tamaño 1, el umbral 0,50 es demasiado alto o las señales están demasiado dispersas.
- *Inestabilidad*: si perturbar los pesos ±20% cambia la asignación de >15% de los eventos, los procesos no son entidades robustas sino artefactos de calibración, y hay que retroceder a reportar sólo el núcleo estable.

**5. Implementabilidad.**
Computable en su mayor parte. Lo que falta, con precisión:
- fecha del acto (ficha 1) — afecta `w_temp`;
- diccionarios de normalización de actores, proyectos y sitios;
- identificadores de expediente (ficha 10): sin ellos, `w_exp` es un proxy y el eje institucional de toda la ontología queda apoyado en inferencia;
- ausencia de gold standard: sin él no se puede *validar*, sólo *falsar por consistencia interna* (las tres pruebas de arriba). Es una diferencia importante: mi ontología puede ser refutada con los datos actuales, pero no puede ser confirmada.

---

## 5. CONTROVERSIA

**1. Definición conceptual.**
Una **controversia** es un desacuerdo público en el que el objeto en disputa es la *definición de la situación*: qué es verdad, qué es riesgo aceptable, qué cuenta como impacto, qué autoridad es competente. Las partes pueden no estar establemente formadas, las posiciones se reconfiguran, y el desenlace es indeterminado porque lo que se disputa es el marco. Sigo aquí la tradición de la sociología de las controversias (el desacuerdo es productivo y abierto, y las identidades de los actores son un efecto y no una premisa), contra la tentación de tratar toda disputa como conflicto de intereses entre partes dadas.
La controversia no es una fase previa al conflicto ni un conflicto débil: es un régimen distinto de disputa. Un proceso puede ser controversia sin volverse nunca conflicto (una discusión técnica sobre el modelo hidrogeológico de un salar) y un conflicto puede correr sin controversia (nadie discute los hechos; se discute quién gana).

**2. Unidad de análisis.**
El **objeto en disputa más el campo de enunciados** que lo rodea, no la díada de actores. Predicar "controversia" de un par de actores es un error de tipo: la controversia se define por la inestabilidad de las posiciones, y por lo tanto su unidad no puede presuponer partes fijas.

**3. Regla operacional.**
Sobre el conjunto de eventos que comparten objeto en disputa en una ventana móvil de 12 meses:
- `entropía_rol`: entropía de la distribución de `llm_dte_tipo` y `llm_ddo_tipo`. Alta entropía (≥0,7 del máximo) = partes inestables.
- `mix_acción`: proporción de `llm_accion` en la clase epistémico-procedimental {aprobación ambiental, consulta indígena, estudio, informe, adenda, resolución} sobre el total. Controversia si ≥0,6.
- `ausencia_de_costo`: proporción de acciones de imposición de costo (protesta, sanción, ocupación, demanda) < 0,2.
Se declara `régimen = controversia` para ese tramo del proceso si las tres condiciones se cumplen. El régimen es un **atributo de tramo**, no del proceso entero: un proceso alterna regímenes.

**4. Condición de falsación.**
Si en el corpus los tramos que cumplen las tres condiciones coinciden >90% con tramos donde igualmente existe una díada estable y activa, entonces la distinción controversia/conflicto no es empíricamente separable *con datos de prensa*, y debe degradarse: pasa de clase a atributo continuo ("grado de indeterminación del marco") de la ficha 6. Falsación inversa: si aparecen tramos con alta entropía de rol que sin embargo la lectura cualitativa muestra como conflictos plenos mal extraídos por el LLM, entonces `entropía_rol` mide error de extracción y no inestabilidad de posiciones — hay que testearlo comparando entropía de rol contra el número de medios que cubren el mismo acto (si la entropía baja al fusionar menciones, era ruido).

**5. Implementabilidad.**
Computable con lo disponible, pero débil: es el concepto que más depende de la calidad de `llm_dte_tipo`/`llm_ddo_tipo`. Falta, para hacerlo sólido: extracción de *pretensiones* (qué se afirma), no sólo de actores y acciones. Sin claim extraction, "controversia" se mide por la ausencia de marcadores de conflicto, que es una definición negativa y por tanto frágil.

---

## 6. CONFLICTO

**1. Definición conceptual.**
Un **conflicto** es una relación social de oposición sostenida entre partes identificables respecto de un bien en disputa, en la que al menos una parte impone o amenaza con imponer costos a la otra para modificar su conducta. Tres notas: es *relación* (no atributo de un actor ni de un lugar), es *sostenida* (un incidente aislado no es conflicto), y supone *imposición de costo* (lo que la distingue de la controversia). No exijo violencia ni ilegalidad: el recurso judicial es imposición de costo.
Consecuencia importante: "el conflicto de Quintero" es una expresión mal formada en mi ontología. Quintero es un territorio; los conflictos son relaciones entre partes que ocurren allí.

**2. Unidad de análisis.**
La **díada** ⟨parte demandante (o coalición), parte demandada⟩ **× objeto en disputa**. Ni el documento, ni el territorio, ni el proyecto. Aquí insisto porque es el error más frecuente del campo: se cuentan "conflictos por comuna", lo que agrega relaciones heterogéneas en una unidad geográfica y hace imposible distinguir un territorio con un conflicto crónico de uno con cinco conflictos breves.

**3. Regla operacional.**
Díada `(A, B, o)` es conflicto si:
- ≥3 eventos con esa díada (con solapamiento de coalición ≥0,5 para agrupar demandantes múltiples) sobre el mismo objeto `o`;
- extensión temporal ≥6 meses entre el primer y el último evento;
- ≥1 evento con `llm_accion` en la clase de costo `C` = {recurso judicial, protesta, sanción, demanda, ocupación, paralización, denuncia};
- direccionalidad registrada: se conserva quién impone a quién en cada evento (el conflicto es asimétrico y la asimetría puede invertirse).

**4. Condición de falsación.**
Sospecho un sesgo estructural de atribución: la prensa (y el LLM que la lee) nombra como `llm_ddo` a la autoridad que emite el acto (SEA, Comité de Ministros, SMA) cuando el adversario material es la empresa. Prueba: tabular `llm_ddo_tipo` cruzado por `llm_accion`. Si en las acciones judiciales el demandado es abrumadoramente estatal mientras en las protestas es empresarial, entonces la díada extraída no es la díada del conflicto sino el par procesal del vehículo, y hay que introducir un tercer rol —**árbitro/regulador**— y redefinir la díada como ⟨demandante, titular del proyecto⟩ con el Estado en posición de tercero. Yo apuesto a que esta falsación se cumple, y la ontología debe estar lista para incorporar el rol de tercero. Segunda falsación: si al agrupar coaliciones con umbral 0,5 se fusionan movimientos claramente distintos (pescadores artesanales y ONG internacionales), el umbral confunde alianza puntual con actor colectivo.

**5. Implementabilidad.**
Computable. Falta: (a) tipología de rol que incluya *tercero* (regulador, juez, árbitro), hoy colapsada en demandado; (b) resolución de coaliciones (los demandantes vienen como string único, no como conjunto). Sin (a), el conteo de conflictos con el Estado como demandado está inflado y el conflicto empresa-comunidad subestimado.

---

## 7. MACROPROCESO

**1. Definición conceptual.**
Un **macroproceso** es una formación de segundo orden que liga varios procesos porque comparten una condición común cuya alteración modifica simultáneamente las condiciones de todos: un territorio-en-riesgo (una bahía, un salar, una cuenca), un instrumento de política (una ley, una estrategia nacional), o un régimen sectorial (la descarbonización). La ligazón no es temática ni de coocurrencia: es de **interdependencia de condiciones**. Si el cierre de la Fundición cambia lo que es exigible a Ventanas II, hay macroproceso; si simplemente ambos aparecen en la misma nota, no.
El macroproceso es lo que permite hablde "zona de sacrificio" sin colapsar los conflictos que la componen: el territorio es el nivel macro, no el nivel del conflicto.

**2. Unidad de análisis.**
Un **conjunto de procesos**: nodo de segundo orden en la retícula. Su unidad no es el documento ni el evento. Los eventos pertenecen a él sólo por herencia (`⊑`), con una excepción sustantiva: hay eventos que pertenecen **directamente** al macroproceso y a ningún proceso (la crisis de intoxicaciones de Quintero; la promulgación de la Estrategia Nacional del Litio). Esos eventos son la prueba de que el macroproceso no es un mero agregado.

**3. Regla operacional.**
Construir grafo de segundo orden `G2` sobre procesos. Arista `p_i — p_j` si se cumple ≥2 de:
- comparten `SITIO` al nivel funcional (bahía, salar, cuenca), no meramente administrativo;
- comparten `INSTRUMENTO` (ley, estrategia, plan de descontaminación, decreto) nombrado en ≥3 eventos de cada uno;
- ≥5 documentos-puente mencionan ambos proyectos **y** contienen una acción (no son puros recuentos periodísticos);
- comparten ≥1 actor demandante de tipo comunidad/organización territorial con presencia en ambos.
`MACROPROCESO` = componente conexa de `G2` con ≥2 procesos, más los eventos de pertenencia directa (aquellos cuyo objeto es el sitio funcional o el instrumento, no un proyecto).

**4. Condición de falsación.**
Si los documentos-puente son mayoritariamente del género "balance/ranking/los N conflictos del año", el macroproceso es un artefacto del género periodístico y no una interdependencia. Prueba: filtrar puentes por presencia de acción performativa y ver si la arista sobrevive. Si al filtrar se cae >70% de las aristas de `G2`, el nivel macro no está sostenido por los datos y debe reportarse como hipótesis, no como estructura. Segunda falsación: si un macroproceso resulta ser toda una región-década (todo Antofagasta 2010-2026), la ligazón por sitio funcional está operando como ligazón administrativa y el criterio falló.

**5. Implementabilidad.**
Parcialmente computable. Faltan dos insumos que no están en el corpus:
- un **crosswalk de sitios funcionales** (bahía Quintero = {Ventanas, Quintero, Puchuncaví, Concón}; Salar de Atacama = {San Pedro de Atacama, comunidades atacameñas, SQM/Albemarle}); ~20–30 entradas curadas a mano cubren los casos relevantes;
- un **léxico de instrumentos** (Ley 21.546, Estrategia Nacional del Litio, PPDA Concón-Quintero-Puchuncaví, CEOL, Plan de Retiro de Centrales a Carbón). También curable a mano.
Ambos son trabajo de horas, no de meses, y sin ellos el nivel macro es indetectable.

---

## 8. TERRITORIO

**1. Definición conceptual.**
El **territorio** no es una coordenada ni una unidad administrativa: es el sitio socialmente constituido cuya alteración está en juego, definido a la escala que las propias partes invocan. Cuando los pescadores de Coronel hablan de la bahía y Enel habla de la unidad generadora, no hay un desacuerdo de precisión: hay una disputa de escala, y la escala es parte del objeto en disputa. La ontología debe registrar el territorio como **conjunto multi-escalar de sitios con dos relaciones distintas**, no como un valor único.

**2. Unidad de análisis.**
`SITIO`, entidad tipada, con:
- relación de **contención administrativa** (instalación ⊂ localidad ⊂ comuna ⊂ provincia ⊂ región), que es un árbol;
- relación de **co-pertenencia funcional/ecológica** (bahía, cuenca, salar, sistema de fallas, corredor de transmisión), que **no** es un árbol y atraviesa las fronteras administrativas.
Predicar territorio de un documento produce un valor único y por lo tanto destruye la multi-escalaridad. La unidad correcta es el conjunto `SITIOS(evento)`, no `lugar(documento)`.

**3. Regla operacional.**
- Semilla: `llm_lugar` + `llm_lugar_tipo` + `geo_comuna/prov/reg` → nodo `SITIO` con tipo.
- Contención: derivada de los campos geo (jerarquía administrativa chilena, tabla estándar).
- Co-pertenencia funcional: tabla curada (ver ficha 7). Un sitio puede pertenecer a varios agregados funcionales.
- Escala del objeto en disputa: se asigna al evento la **escala más fina** mencionada, y se conserva el conjunto ascendente completo. Umbral de conflicto de escala: si dentro de un proceso los eventos invocan escalas incompatibles (instalación vs bahía) en ≥25% de los casos, se marca `disputa_de_escala = true` — que es un atributo sustantivo del conflicto, no un problema de datos.

**4. Condición de falsación.**
Si en un mismo proceso los documentos asignan sitios no anidables y sin mapeo consistente (una nota dice "Salar de Atacama", otra "comuna de San Pedro", otra "Antofagasta") con más de dos escalas simultáneas en >40% de los eventos, entonces `llm_lugar` no captura el objeto territorial sino la referencia geográfica más disponible al redactor, y el territorio no puede usarse como señal de identidad de proceso (habría que bajar `w_sitio` a 0). Esto es testeable directamente y lo considero un riesgo alto en los casos de litio.

**5. Implementabilidad.**
Computable con la tabla de crosswalk pendiente. `llm_lugar` al 98,5% es el campo más completo del corpus, lo que lo hace tentador como clave de agregación — y es precisamente por eso peligroso: es el atajo que produce sobreagregación territorial (§ ficha 17). Mi ontología lo pondera bajo a propósito.

---

## 9. POLÍTICA PÚBLICA

**1. Definición conceptual.**
Una **política pública** es una intervención estatal programática que redefine las reglas, los plazos o los bienes en juego para un conjunto de procesos. Ontológicamente no es un proceso más: es un **generador exógeno de aristas y de eventos** que altera simultáneamente varias trayectorias. Al mismo tiempo es objeto de contención propia (la Estrategia Nacional del Litio es disputada como tal), de modo que la política tiene doble estatus: nodo-instrumento en la retícula y objeto en disputa de un proceso de nivel nacional. La ontología acepta ese doble estatus explícitamente en vez de forzar una elección.

**2. Unidad de análisis.**
`INSTRUMENTO`, entidad nombrada con vigencia temporal y ámbito (sectorial, territorial, sectorial-territorial). Vinculada a procesos por aristas `regula`, y a eventos por aristas `promulga/modifica/aplica`. No es un tópico ni una clase de documentos.

**3. Regla operacional.**
- Detección: léxico curado de instrumentos + patrón de leyes (`Ley 21\.\d{3}`, `D.S. N°`, `Decreto`), más nombres propios de programas (Estrategia Nacional del Litio, Plan de Descarbonización, PPDA, CEOL, Consulta Indígena del Convenio 169).
- Un instrumento se instancia como nodo si aparece en ≥5 eventos.
- Aristas `regula(instrumento, proceso)`: si ≥3 eventos del proceso lo mencionan, o si un evento terminal del proceso es un acto del instrumento (p. ej. el cierre de la Fundición bajo Ley 21.546).
- Se registra `fecha_vigencia` para poder fechar el cambio de reglas y evaluar discontinuidades de régimen (antes/después).

**4. Condición de falsación.**
Si los instrumentos detectados sólo aparecen como mención de contexto y nunca como agente de un evento terminal, entonces son *marco* y no *nodo*, y deben degradarse a atributo de época. Prueba concreta: para cada instrumento, contar eventos donde es agente. Si <10% de sus menciones son de agencia, degradar. Segunda falsación, más interesante: si un instrumento aparece como objeto en disputa con díada estable (comunidades atacameñas vs Estado por la Estrategia del Litio), entonces genera su propio proceso y la ontología debe permitir que un `INSTRUMENTO` sea simultáneamente nodo regulador y objeto de un `PROCESO` — lo cual admito de antemano, pero exige cuidado para no contar dos veces sus eventos.

**5. Implementabilidad.**
Computable con léxico curado (pendiente). No hay campo de política pública en el corpus; se deriva del texto. Riesgo: la detección por nombre propio favorece políticas mediáticas y omite regulación técnica (normas de emisión, resoluciones de la CNE) que puede ser más determinante y menos noticiosa.

---

## 10. EXPEDIENTE (caso administrativo/judicial)

**1. Definición conceptual.**
Un **expediente** es un contenedor institucional con identidad procedimental propia: se abre formalmente, tiene una materia, una jurisdicción, partes procesales, una secuencia de actuaciones reglada y un estado terminal. Su identidad no depende de que la disputa social continúe ni de que las partes sigan enfrentadas: es identidad *institucional*, definida por la norma que lo constituye. Es la unidad que la sociología del derecho toma como natural y que la sociología del conflicto tiende a ignorar; mi ontología la necesita porque es el único anclaje no discrecional de continuidad.

**2. Unidad de análisis.**
El caso, no el proyecto, no el conflicto, no el actor. Un proyecto puede tener 12 expedientes; un expediente puede abarcar varios proyectos (una consulta indígena territorial). El error de tipo dominante aquí es tratar el proyecto como si fuera el expediente: es lo que hace que "Dominga" parezca un caso cuando son al menos seis.

**3. Regla operacional.**
La prensa casi nunca entrega rol o número de expediente. Por lo tanto `EXPEDIENTE*` es **inferido**, y lo marco siempre con asterisco para que nadie lo confunda con el objeto institucional real.
Clave proxy: `⟨institución/jurisdicción, materia, partes procesales, ventana de apertura⟩`.
- `institución`: extraída del texto (SEA, Comité de Ministros, Primer/Segundo/Tercer Tribunal Ambiental, Corte de Apelaciones, Corte Suprema, Tribunal Constitucional, SMA, Juzgado de Letras del Trabajo, Ministerio Público).
- `materia`: derivada de `llm_accion` + objeto (evaluación ambiental, sanción, recurso de protección, reclamación, demanda laboral, querella penal).
- Regla de separación (deliberadamente conservadora en favor de separar): dos conjuntos de eventos son expedientes distintos si difieren en **institución** o en **materia**, aun cuando compartan proyecto, lugar y partes. Bocamina lo exige.
- Regla de unión: eventos de la misma institución y materia con partes compatibles y sin gap >36 meses son el mismo `EXPEDIENTE*`.

**4. Condición de falsación.**
Si en el subconjunto de documentos que sí citan rol/número (habrá algunos: "causa R-XX-2021 del Segundo Tribunal Ambiental") el proxy separa lo que el rol une, el proxy sobre-fragmenta y hay que relajar la separación por materia. Si el proxy une lo que el rol separa (dos reclamaciones distintas ante el mismo tribunal por el mismo proyecto en el mismo año), la ventana temporal es demasiado laxa. Este es el único punto de la ontología donde existe un ancla de verdad parcial dentro del propio corpus, y hay que explotarlo: extraer roles donde aparezcan y usarlos como gold standard *local* de identidad institucional.

**5. Implementabilidad.**
El eslabón más débil de toda la ontología. Computable sólo como proxy. Lo que falta, exactamente:
- registros públicos del SEA (fichas de proyecto, RCA, expedientes de evaluación), de la SMA (procedimientos sancionatorios con ROL), de los Tribunales Ambientales y del Poder Judicial;
- un cruce por nombre de proyecto + fecha para inyectar identificadores reales.
Estos datos existen y son públicos. Sin ellos, toda afirmación sobre "identidad institucional" en este trabajo es inferida de prensa, y debe declararse como tal en cualquier publicación. Con ellos, la ontología pasa de plausible a verificable. Es la brecha de datos de mayor valor después de la fecha del acto.

---

## 11. IDENTIDAD

**1. Definición conceptual.**
La **identidad** de un proceso es el criterio en virtud del cual dos eventos separados en el tiempo pertenecen al mismo proceso. Hay dos criterios irreducibles:
- **Identidad institucional** `I_inst`: continuidad de un expediente, una RCA, un contrato, una causa. Es formal, verificable, y se extingue cuando el vehículo se extingue.
- **Identidad contenciosa** `I_cont`: continuidad de una disputa entre las mismas partes por el mismo bien en disputa, aunque cambie el vehículo institucional. Es sustantiva, requiere juicio sobre "el mismo bien", y sobrevive al cierre de los vehículos.
No coinciden, y no coinciden de dos maneras distintas y ambas sociológicamente informativas: **una disputa puede fragmentarse en muchos expedientes** (estrategia de multiplicación de vehículos, Bocamina) y **un expediente puede englobar varias disputas** (una ley de cierre que resuelve institucionalmente lo que socialmente sigue abierto, Ley 21.546).

**Mi decisión, y su justificación.** Rechazo las dos salidas fáciles.
- *Dos jerarquías paralelas* (un árbol institucional y un árbol contencioso, cada uno con sus documentos) es incorrecto porque duplica los eventos, desincroniza los conteos y, sobre todo, hace inexpresable la relación entre ambas: se pierde justo el objeto de interés.
- *Una jerarquía con la otra como atributo* es incorrecto porque subordina arbitrariamente una identidad a la otra, y quien elija institucional como primaria producirá una descripción legalista del conflicto, mientras quien elija contenciosa producirá una descripción que no puede auditarse.
**Mi solución: un único conjunto de nodos (eventos) con dos relaciones de equivalencia declaradas sobre él.** `I_inst` y `I_cont` son dos morfismos distintos sobre el mismo `V`. "Proceso" es siempre `proceso-bajo-R`, y `R` es un parámetro de la consulta, no una propiedad del objeto. La ontología es **relacional, no jerárquica**.
Lo decisivo: esto convierte el desalineamiento en un **objeto medible de primera clase**. Defino la *matriz de desalineamiento* `M[i][j] = |P_inst_i ∩ P_cont_j|` y dos índices derivados:
- **índice de fragmentación institucional** de una disputa: número de expedientes distintos por proceso contencioso;
- **índice de subsunción institucional**: número de disputas distintas por expediente.
Estas dos cifras son, a mi juicio, el aporte sociológico principal que esta ontología habilita: describen la *forma institucional del conflicto*, no sólo su intensidad.

**2. Unidad de análisis.**
El **par de eventos**. Este es el punto más importante de toda la ficha y quizá del documento: la identidad es un predicado *diádico*, no una etiqueta de objeto. Todo el campo lo trata como etiqueta ("este documento es del proceso Dominga") y por eso hereda las patologías del clustering duro. Si la identidad es diádica, entonces (a) es evaluable por pares (que sí se puede anotar sin gold standard global: basta anotar pares), (b) admite grados, y (c) no exige transitividad. Y de hecho **no exijo transitividad**: `I_cont` no es transitiva en general (A comparte objeto con B, B con C, A con C no), y forzar la clausura transitiva es lo que produce componentes gigantes. Cuando construyo componentes, lo hago con umbral de densidad interna, no por clausura.

**3. Regla operacional.**
- `I_inst(e1,e2) = 1` si `EXPEDIENTE*(e1) = EXPEDIENTE*(e2)` (ficha 10).
- `I_cont(e1,e2) = 1` si: solapamiento de coalición demandante ≥0,5 **y** objeto en disputa equivalente **y** (mismo `SITIO` funcional **o** mismo `llm_proyecto` **o** mismo `INSTRUMENTO`), sin restricción temporal.
- Equivalencia de objeto en disputa: por ahora, proxy = `⟨tipo de bien afectado, sitio funcional⟩` donde el tipo de bien se infiere del tipo de demandante y de acción (salud/aire, agua, pesca/mar, tierra/territorio indígena, empleo/condiciones laborales, patrimonio, biodiversidad). Este proxy es el punto de mayor discrecionalidad de la ontología y hay que declararlo.
- Componentes: subgrafos con densidad interna ≥0,3 bajo la relación elegida, no clausura transitiva.

**4. Condición de falsación.**
- Si `I_inst` e `I_cont` producen recubrimientos que coinciden en >90% (medido con la matriz `M`: casi diagonal), el esquema dual es complejidad innecesaria y debe colapsarse a uno.
- Si se cruzan masivamente pero de forma desestructurada (M densa, sin bloques), entonces una o ambas relaciones son ruido y no capturan identidad alguna.
- La ontología sobrevive sólo si `M` muestra **bloques interpretables**: filas con muchas columnas (disputa multi-expediente: Bocamina) y columnas con muchas filas (expediente multi-disputa: Ley 21.546). Predicción falsable y concreta.

**5. Implementabilidad.**
`I_cont` es computable con lo disponible más normalización de actores; `I_inst` sólo como proxy (ficha 10). Falta crítico: **extracción del bien en disputa** como campo propio. Hoy lo infiero del tipo de actor y de acción, lo que es circular (uso la díada para definir el objeto y el objeto para definir la díada). Una columna LLM `bien_en_disputa` con vocabulario cerrado de ~10 categorías rompería la circularidad y es la tercera extracción prioritaria (tras fecha del acto e IDs de expediente).

---

## 12. CONTINUIDAD

**1. Definición conceptual.**
La **continuidad** es la propiedad de un proceso de seguir siendo el mismo a través del cambio: de vehículo institucional, de composición de las partes, de repertorio de acción, o de interrupciones en la actividad. Es un problema clásico de identidad numérica a través del tiempo (la nave de Teseo), y su carácter es **decisorio, no observacional**: no se descubre en los datos, se estipula con un criterio y luego se aplica consistentemente. La honestidad ontológica consiste en declarar el criterio, no en pretender que los datos lo dictan.
Distingo dos continuidades correspondientes a las dos identidades: continuidad institucional (el expediente sigue vigente o su sucesor legal lo continúa) y continuidad contenciosa (la disputa persiste con el mismo objeto y partes compatibles).

**2. Unidad de análisis.**
El **par de tramos** (o par de componentes candidatas): ⟨tramo anterior, tramo posterior⟩ con el intervalo entre ellos. No el proceso (que es el resultado de aplicar continuidad) y no el documento.

**3. Regla operacional.**
Continuidad entre tramos `t1 → t2`:
- (a) **Anáfora textual explícita**: los documentos de `t2` referencian el pasado de `t1` (patrones: "el proyecto rechazado en 20XX", "la misma central", "por segunda vez", "tras el fallo de", "revive", "vuelve a"). Señal fuerte y directamente medible; la prensa es un buen instrumento para esto porque *su trabajo es contextualizar*.
- (b) **Sucesión institucional**: `t2` contiene un acto que toma como objeto un acto de `t1` (una reclamación contra una resolución; una nueva evaluación del mismo proyecto).
- (c) **Persistencia de díada y objeto** (ficha 11).
Regla: continuidad institucional si (b); continuidad contenciosa si (c) y, como refuerzo, (a). Si sólo hay (a) sin (b) ni (c), se registra `continuidad_narrativa` — la prensa afirma continuidad que la estructura no sostiene. Ese caso es informativo y no debe descartarse: es la construcción mediática de la saga.

**4. Condición de falsación.**
Si `continuidad_narrativa` sin respaldo estructural es frecuente (>25% de los enlaces), entonces la anáfora periodística no es evidencia de continuidad del proceso sino de un género narrativo, y (a) debe perder su condición de señal y pasar a variable de interés propio. Falsación del concepto mismo: si al aplicar (b) y (c) los resultados difieren sistemáticamente en los casos largos, entonces "continuidad" no admite una respuesta única y la ontología debe *reportar dos respuestas* en lugar de una — que es exactamente lo que el diseño relacional de la ficha 11 permite hacer sin contorsión.

**5. Implementabilidad.**
(a) es computable hoy (patrones + LLM ligero sobre el texto). (b) requiere que el acto tenga objeto-acto, es decir una relación evento→evento que hoy no se extrae: falta una columna `acto_objeto_de` (¿este acto se dirige contra un acto anterior? ¿cuál?). Sin ella, la sucesión institucional se infiere sólo por coincidencia de institución y materia, que es débil.

---

## 13. CIERRE

**1. Definición conceptual.**
El **cierre** es el retiro del objeto de disputa del campo de lo disputable, sin que ninguna parte conserve un vehículo activo de pretensión. Es un estado, no un evento; y es **multidimensional**, lo que constituye a mi juicio el punto donde más ontologías del campo se rompen. Distingo tres cierres que no se implican entre sí:
- **cierre institucional**: el expediente termina (resolución firme, archivo, desistimiento).
- **cierre material**: el objeto físico deja de operar o de existir (la central se desconecta, la faena se paraliza, el proyecto se retira).
- **cierre contencioso**: la disputa se extingue — no hay pretensiones vigentes ni vehículos abiertos entre las partes por ese bien.
Un mismo hecho puede ser cierre en una dimensión y apertura en otra: el cierre material de una central **abre** un expediente de plan de cierre, de fiscalización, de pasivos ambientales y, a veces, un conflicto laboral nuevo. El cierre material es, con frecuencia, la causa próxima de nueva contención.

**2. Unidad de análisis.**
El par ⟨proceso (o expediente, o instalación), dimensión⟩. Un booleano `cerrado` sobre un proceso es un error de tipo. Además: el cierre institucional se predica del `EXPEDIENTE*`; el material, de la **instalación**; el contencioso, de la **díada × objeto**. Tres unidades distintas para tres predicados que el lenguaje ordinario colapsa en una palabra.

**3. Regla operacional.**
- **Cierre institucional** de `EXPEDIENTE*`: último evento con `llm_accion` terminal (fallo firme, archivo, resolución de término, desistimiento) **y** sin eventos posteriores del mismo expediente por ≥24 meses. Si el intervalo posterior está censurado por el fin del corpus (2026), estado = `indeterminado`.
- **Cierre material** de instalación: evento con `llm_accion` ∈ {cierre, desconexión, paralización definitiva, retiro de proyecto} cuyo objeto es la instalación, con fecha. Es puntual y verificable; es el único de los tres que la prensa reporta bien.
- **Cierre contencioso** de ⟨díada, objeto⟩: sin eventos de la díada sobre el objeto por ≥36 meses **y** sin `EXPEDIENTE*` abierto **y** presencia de un evento de tipo acuerdo/resolución firme/retiro. Sin ese tercer requisito, no es cierre: es silencio (ficha 15).
- Todos los cierres se registran con `evidencia` y `censura` explícitas.

**4. Condición de falsación.**
Cualquier evento posterior de la misma díada sobre el mismo objeto refuta el cierre contencioso (y no el material). La fiscalización posterior al cierre de Ventanas es exactamente este caso, y no es una anomalía que haya que explicar: es la razón por la cual las tres dimensiones deben separarse. Falsación del criterio de 36 meses: si la distribución de gaps intra-proceso tiene masa apreciable más allá de 36 meses (reactivaciones a 5 años, como Dominga), el umbral produce cierres falsos y debe subirse o —mejor— reemplazarse por un umbral derivado de la distribución empírica de gaps (percentil 90 de los gaps observados que fueron seguidos de reactivación).

**5. Implementabilidad.**
Cierre material: computable y confiable. Cierre institucional: computable como proxy, limitado por la ficha 10 y por la censura a la derecha. Cierre contencioso: **estructuralmente subdeterminado con datos de prensa** — requiere saber que no hay vehículos abiertos, y la ausencia de vehículos no es observable en prensa. Falta: registros de expedientes vigentes. Sin ellos, el cierre contencioso debe declararse casi siempre `indeterminado`, y sostengo que declararlo así es más correcto que estimarlo.

---

## 14. REACTIVACIÓN

**1. Definición conceptual.**
La **reactivación** es la reanudación de actividad contenciosa sobre el mismo objeto en disputa después de un intervalo sin eventos, típicamente mediante un **vehículo institucional nuevo**. Sociológicamente es el fenómeno más interesante de la temporalidad del conflicto: muestra que el conflicto no se resuelve, se *suspende*, y que la capacidad de reactivar depende de la disponibilidad de nuevos vehículos (una reforma procesal, un cambio de gobierno, un nuevo estándar de consulta indígena). La reactivación es, por eso, un indicador de **estructura de oportunidad institucional**, no de intensidad de la movilización.

**2. Unidad de análisis.**
El par ⟨intervalo, proceso⟩: es un predicado sobre un intervalo *interno* al proceso, con eventos atestiguados a ambos lados. No es un atributo de documento ni de evento aislado.

**3. Regla operacional.**
Dado un proceso `p` y un gap `[t_a, t_b]` entre eventos consecutivos:
- `gap ≥ 12 meses`;
- `≥2 eventos` en los 90 días siguientes a `t_b` (para excluir menciones sueltas);
- identidad de objeto en disputa a ambos lados (ficha 11);
- tipificación obligatoria: `mismo EXPEDIENTE* → continuación` (no es reactivación, es lentitud procesal); `EXPEDIENTE* nuevo → reactivación con cambio de vehículo`; `INSTRUMENTO nuevo → reactivación por cambio de reglas`.
Se registra además `desencadenante`: el primer evento del tramo posterior y su tipo.

**4. Condición de falsación.**
Si las reactivaciones detectadas se concentran en ciclos mediáticos (meses preelectorales, aniversarios de catástrofes, cierres de año) y su primer evento no es un acto institucional fechable sino una nota de contexto, entonces lo detectado es reactivación *de la cobertura*, no del proceso. Prueba directa y barata: distribución del tipo de `desencadenante`. Si >50% de las reactivaciones tienen como desencadenante un `COMENTARIO` y no un evento performativo, el concepto está midiendo atención. Segunda falsación: si al obtener fechas del acto (ficha 1) muchas "reactivaciones" desaparecen porque los eventos siempre estuvieron ahí y sólo se publicaron tarde, el gap era un artefacto de publicación.

**5. Implementabilidad.**
Computable, pero su validez depende enteramente de la fecha del acto. Es el concepto más vulnerable al desfase publicación/acontecimiento. Con la fecha del acto extraída, es sólido; sin ella, cada reactivación es una hipótesis.

---

## 15. LATENCIA

**1. Definición conceptual.**
La **latencia** es el estado de un proceso en un intervalo en que la disputa persiste —las pretensiones siguen vigentes, los vehículos siguen abiertos o disponibles, las partes siguen constituidas— pero no produce episodios observables. Latencia no es ausencia de conflicto: es conflicto sin manifestación. Y aquí está el punto: la latencia es una afirmación sobre lo que ocurre *en la ausencia de datos*, y por lo tanto tiene un estatus epistemológico distinto de todos los demás predicados de esta ontología.

**2. Unidad de análisis.**
Un **intervalo cerrado a ambos lados por episodios atestiguados**, interno a un proceso. Esta es la restricción más importante de la ficha y la defiendo sin matices: **la latencia no es predicable de un intervalo abierto a la derecha**. Si el último evento observado de un proceso es de 2019 y el corpus termina en 2026, el intervalo 2019–2026 no es latencia: es censura. Puede ser latencia, cierre no cubierto, o proceso extinto, y los datos no discriminan.

**3. Regla operacional.**
- `gap ≥ 12 meses` entre dos eventos del mismo proceso, **ambos atestiguados** → candidato.
- El proceso no tiene cierre contencioso declarado en ese punto.
- Si además hay evidencia de vehículo abierto durante el gap (documento dentro del gap que menciona un procedimiento en curso sin ser evento, p. ej. "el caso sigue en el Tribunal Ambiental"), la latencia pasa de `inferida` a `respaldada`.
- **Intervalos abiertos a la derecha** → estado `indeterminado`, con las tres alternativas explícitas: {latencia, cierre_no_observado, no_cobertura}. Nunca se resuelve por defecto.

**¿Es declarable en tiempo real?** No. Y un sistema que declara latencia en línea está afirmando algo inobservable: afirma que la disputa persiste durante un intervalo cuyo cierre por la derecha aún no ha ocurrido. Formalmente, la latencia en línea es una **predicción** (la probabilidad de que haya un evento futuro que cierre el intervalo), no una **clasificación**. Se puede hacer —un modelo de supervivencia con riesgo de reactivación—, pero entonces hay que llamarla por su nombre: *hazard de reactivación*, con intervalo de confianza, no "estado latente". Mi ontología permite lo primero y prohíbe lo segundo, porque la diferencia no es de precisión sino de tipo de enunciado.

**4. Condición de falsación.**
Si al cruzar con registros administrativos (o con documentos que aparecen dentro del gap y describen actuaciones no cubiertas) se descubre que en los intervalos declarados latentes sí hubo actos institucionales, entonces esos intervalos eran **invisibilidad**, no latencia. Si esto ocurre en la mayoría de los gaps auditados, la conclusión correcta no es ajustar el umbral: es que **la latencia no es medible con prensa sola** y debe eliminarse del vocabulario declarativo del sistema, quedando sólo como hipótesis marcada.

**5. Implementabilidad.**
Parcialmente computable, con la restricción de bilateralidad. Falta, para hacerla honesta: calendarios administrativos (SEA/SMA/tribunales) que permitan distinguir "no pasó nada" de "no se cubrió lo que pasó". Es exactamente el mismo insumo que la ficha 10; su ausencia limita simultáneamente identidad institucional, cierre y latencia. Un solo dataset resolvería tres cuellos de botella.

---

## 16. FRAGMENTACIÓN

**1. Definición conceptual.**
Hay que distinguir dos cosas que la palabra confunde, y la confusión es costosa:
- **Fragmentación analítica**: error de medición en que un proceso único se divide en varias unidades del sistema.
- **Fragmentación institucional**: fenómeno social real en que una disputa única se despliega deliberadamente en múltiples expedientes, jurisdicciones y materias. Es una *estrategia*, tanto de los demandantes (multiplicar vehículos para multiplicar oportunidades) como de los titulares (dividir para desgastar).
La segunda es un hallazgo; la primera es un defecto. Un sistema que no las distingue reportará como error lo que es estructura, o al revés.

**2. Unidad de análisis.**
Fragmentación analítica: el **recubrimiento** producido, comparado contra un criterio de identidad. Fragmentación institucional: el **proceso contencioso**, medido por su número de expedientes (índice de la ficha 11).

**3. Regla operacional.**
Detección de candidatos: dos componentes `c1`, `c2` bajo la relación elegida tales que
- comparten díada (solapamiento ≥0,5) **y** sitio funcional, **y**
- sus soportes temporales **se entrelazan** (no son meramente contiguos: definir índice de entrelazamiento = proporción de eventos de `c1` que caen dentro del rango temporal de `c2` y viceversa; sospechoso si ≥0,3).
Luego, **discriminación obligatoria por objeto en disputa**:
- si `bien_en_disputa(c1) = bien_en_disputa(c2)` → **fragmentación analítica**: hay que unir.
- si difieren → **fragmentación institucional**: son procesos contenciosos distintos que comparten partes y territorio; no unir. Registrar como `multiplicidad de frentes`.

**4. Condición de falsación.**
El criterio "misma díada + mismo sitio + entrelazamiento" es insuficiente por sí solo, y Bocamina lo demuestra: la demanda laboral por asbesto y la causa penal por vertimiento marino comparten empresa, comuna y período, y **no** son el mismo proceso contencioso (distinto demandante-clase: trabajadores vs pescadores; distinto bien: salud laboral vs ecosistema marino). Si el sistema los une, el criterio falló por falta del discriminante de objeto. Recíprocamente: si el discriminante de objeto separa Bocamina I de Bocamina II (mismo bien, misma comunidad, distinta unidad generadora), el proxy de objeto está demasiado fino y confunde instalación con bien en disputa.

**5. Implementabilidad.**
Computable el detector; el discriminante depende de la columna `bien_en_disputa` que **no existe** (ficha 11). Hoy sólo se puede aproximar por `llm_dte_tipo` (trabajadores vs pescadores vs comunidad indígena) + tipo de acción, lo que funciona para Bocamina pero no en general. Es la carencia que más directamente afecta la calidad del resultado sustantivo.

---

## 17. SOBREAGREGACIÓN

**1. Definición conceptual.**
La **sobreagregación** es el colapso de procesos distintos en una sola unidad, típicamente por indexar la identidad en un atributo demasiado inclusivo: el territorio ("el conflicto de Quintero"), la empresa ("los conflictos de Codelco"), el tema ("el litio"), o el tópico de un modelo. Es el error espejo de la fragmentación y es más peligroso porque produce narrativas plausibles: un macroproceso mal etiquetado como proceso se lee bien, tiene muchos documentos, y sus series temporales parecen ricas.

**2. Unidad de análisis.**
El **proceso candidato**, evaluado por su **estructura interna** (no por su tamaño). El tamaño no es evidencia: Dominga es legítimamente grande.

**3. Regla operacional.**
Para cada proceso candidato `p`, sobre el subgrafo de eventos inducido:
- calcular modularidad `Q` de la partición óptima interna (Louvain);
- si `Q ≥ 0,4`, examinar las comunidades detectadas y comparar sus perfiles de ⟨díada, bien en disputa, expediente⟩;
- **veredicto**: sobreagregación si las comunidades difieren en **bien en disputa** o en **díada** (no si difieren sólo en período o sólo en expediente);
- alarmas adicionales, que obligan a la prueba: componente >8% del corpus; ≥3 `llm_proyecto` distintos y no relacionados por titularidad; ≥2 titulares (demandados) empresariales distintos.
Si el veredicto es sobreagregación, el objeto se **promueve a macroproceso** y se subdivide — no se descarta. La sobreagregación bien diagnosticada produce estructura de segundo orden, no basura.

**4. Condición de falsación.**
La modularidad alta es esperable en procesos largos y fasados legítimamente (Dominga: fase evaluación 2013-2017, fase judicial 2021-2024). Si el criterio marca Dominga como sobreagregado, es porque la modularidad temporal está siendo leída como heterogeneidad de objeto: hay que exigir explícitamente que las comunidades difieran en díada u objeto, no en tiempo. Prueba de control: recalcular `Q` sobre un grafo con las aristas temporales removidas; si `Q` cae por debajo del umbral, la modularidad era temporal y el proceso es legítimo.

**5. Implementabilidad.**
Computable. Depende otra vez del `bien_en_disputa`. Sin él, la única alarma robusta es la multiplicidad de titulares empresariales — que es justamente la que separa correctamente Fundición Codelco de Ventanas II, así que algo se puede hacer hoy mismo.

---

## 18. ABSTENCIÓN

**1. Definición conceptual.**
La **abstención** es la negativa explícita y registrada del sistema a emitir un juicio cuando la evidencia subdetermina el predicado. La incorporo como concepto de primera clase, no como manejo de excepciones, porque en un dominio donde no hay gold standard y la fuente es sesgada, **la tasa y la composición de las abstenciones son resultados sustantivos**: dicen qué parte del fenómeno la fuente no permite decidir. Un sistema que nunca se abstiene no es más informativo, es menos honesto: convierte incertidumbre en dato.
Y hay una segunda razón, más fuerte: la abstención mal diseñada es un vehículo de sesgo silencioso. Si el sistema se abstiene exactamente cuando faltan los campos que faltan de manera no aleatoria, la abstención reproduce el sesgo de los datos con apariencia de prudencia.

**2. Unidad de análisis.**
Cada **punto de decisión**, individualmente: mención→acto, acto→evento, par→identidad, proceso→régimen, intervalo→estado, proceso→cierre. La abstención no es un estado global del sistema; es un valor posible de cada predicado, y se reporta por predicado.

**3. Regla operacional.**
Abstenerse cuando:
- (i) faltan los campos clave: `llm_proyecto` vacío **y** `llm_lugar_tipo` genérico (región/país) → no se puede anclar identidad;
- (ii) el puntaje de vínculo cae en la banda de ambigüedad `[0,40 ; 0,60]` (frontera del umbral 0,50);
- (iii) el intervalo está censurado a la derecha (ficha 15);
- (iv) hay **desacuerdo entre menciones del mismo acto**: dos documentos que cubren el mismo acto asignan `llm_dte` o `llm_accion` incompatibles → señal directa de error de extracción, y una de las pocas formas de estimar la fiabilidad del LLM **sin gold standard**. Este mecanismo es valioso por sí mismo: la redundancia de cobertura es un test-retest gratuito.
Se reporta: tasa de abstención por predicado, y **perfil** de lo abstenido (por tipo de acción, tipo de lugar, período, medio).

**4. Condición de falsación.**
Si el perfil de lo abstenido está concentrado en un tipo de caso —y predigo que lo estará: conflictos difusos sin proyecto nombrado (bahías contaminadas, políticas nacionales, consultas indígenas territoriales)— entonces la abstención **no es neutral**: está eliminando sistemáticamente la contención no centrada en proyectos, es decir, reproduciendo un sesgo proyecto-céntrico bajo apariencia de cautela. En ese caso la regla (i) debe reemplazarse por una **clase positiva**: `proceso_difuso`, anclado en `SITIO` funcional o `INSTRUMENTO` en lugar de proyecto. La falsación de la abstención obliga a crear ontología nueva, no a bajar umbrales.

**5. Implementabilidad.**
Enteramente computable hoy. Es el componente más barato y el de mayor rendimiento en credibilidad. El mecanismo (iv) requiere la resolución de correferencia de la ficha 1, que es su prerrequisito.

---

# Aplicación caso por caso

## Caso 1 — Dominga (minera-portuaria, La Higuera; 162 documentos)

**Descripción en la ontología.**
- **Bajo `I_cont`: UN (1) proceso contencioso.** Objeto en disputa estable: la instalación de un complejo minero-portuario en el sistema costero de La Higuera (bien: ecosistema marino / pesca artesanal / conservación). Coalición demandante recurrente (organizaciones locales, pescadores, ONG de conservación, más municipios en algunas fases); titular constante (Andes Iron). El Estado aparece como tercero-árbitro en múltiples posiciones (SEA regional, Comité de Ministros, tribunales), no como adversario material.
- **Bajo `I_inst`: al menos seis (6) procesos institucionales**: evaluación 2013–2017 y su rechazo; nueva evaluación; resolución del Comité de Ministros 2023; causas ante el Tribunal Ambiental; recursos ante la Corte Suprema; requerimiento ante el Tribunal Constitucional. Cada uno con institución y materia propias.
- **Episodios**: 2017 (rechazo), reingreso/nueva evaluación, 2023 (rechazo del Comité), 2024 (revocación judicial), 2025. Entre ellos, gaps que la ontología clasifica como latencia bilateral (2018–2020, si los datos lo confirman) o continuación procesal.

**¿Un proceso con reactivaciones o varios procesos?**
Ambas respuestas son correctas y la pregunta está mal planteada si se exige una sola. **Bajo identidad contenciosa: un proceso con reactivaciones y con múltiples vehículos paralelos.** Bajo identidad institucional: seis procesos, varios simultáneos. La ontología no elige: reporta que el índice de fragmentación institucional de esta disputa es ≈6. Eso *es* la descripción sociológica de Dominga: una disputa única sometida a proliferación de vehículos.

**Punto técnico que este caso obliga:** las causas paralelas (Comité de Ministros, Tribunal Ambiental, Corte Suprema, TC actuando en el mismo período) **no** son bifurcación en procesos distintos ni episodios secuenciales. Son **ramas simultáneas dentro de un proceso contencioso**, representadas como aristas tipadas `bifurcación` desde un evento común y `fusión` hacia el evento que las resuelve. Un modelo que exija episodios disjuntos y secuenciales no puede representar Dominga sin mutilarla — y por eso mi definición de episodio admite solapamiento (ficha 3) y el objeto formal admite aristas tipadas (ficha 4).

## Caso 2 — Bocamina I y II (termoeléctricas Enel, Coronel; 87 documentos)

**¿Bocamina I y Bocamina II son el mismo proceso o dos?**
Respuesta: **el mismo proceso contencioso, dos (o más) procesos institucionales.** Justificación: el bien en disputa es idéntico (aire, mar y salud en Coronel; medios de vida de los pescadores), la díada es idéntica (comunidad/pescadores de Coronel vs Enel), y el cierre de la unidad I funciona como *concesión parcial dentro de una misma disputa*, no como término de una disputa y comienzo de otra. La distinción I/II es una individuación técnica-institucional (unidades generadoras con RCA distintas), no una individuación del conflicto. Tratarlas como dos procesos contenciosos sería dejar que la contabilidad de la empresa defina la unidad de análisis sociológico.

**Los cinco expedientes.** Aplicando la ficha 10 (separar por institución o materia):
1. Cierre unidad I (evaluación/compromiso de retiro).
2. Cierre unidad II.
3. Expediente del vertedero de cenizas (sanitario/ambiental).
4. Demanda laboral por asbesto (judicial laboral).
5. Causa penal por vertimiento marino (Ministerio Público / penal).

**Agrupación en procesos contenciosos:** dos, no uno y no cinco.
- **Proceso contencioso A — "presencia industrial y daño ambiental-pesquero en Coronel"**: expedientes 1, 2, 3 y 5. Mismo bien (aire/mar/salud territorial), misma coalición demandante (comunidad, pescadores, municipio).
- **Proceso contencioso B — "salud laboral / asbesto"**: expediente 4. Distinto demandante-clase (trabajadores y ex-trabajadores), distinto bien (salud laboral, responsabilidad del empleador), distinto régimen jurídico. Comparte empresa, territorio y período con A.
- **Macroproceso "Enel–Coronel"** ⊒ {A, B}: los liga la misma empresa en el mismo territorio, y los episodios de A alteran las condiciones de B (el cierre reconfigura el empleo y por tanto la posición de los trabajadores).

Este caso es la razón por la que la ficha 16 exige el discriminante de objeto en disputa: sin él, A y B se fusionan (misma díada nominal, mismo lugar, mismo período entrelazado) y se produce una sobreagregación que borra la diferencia entre un conflicto ambiental y un conflicto laboral —diferencia que es central, porque los trabajadores están del *otro* lado en el conflicto por el cierre.

**Índices:** fragmentación institucional de A ≈ 4; de B = 1. Sobreagregación evitada por díada-clase.

## Caso 3 — Complejo Ventanas / bahía Quintero–Puchuncaví–Concón (148 documentos)

**¿La Fundición Codelco y Ventanas II son el mismo proceso, el mismo macroproceso, o nada?**
Respuesta: **procesos distintos bajo ambas identidades; el mismo macroproceso.**
- Distintos bajo `I_inst`: titulares distintos (Codelco vs AES Andes), expedientes distintos, instrumentos distintos (Ley 21.546 para el cierre de la fundición; plan de descarbonización y regulación de emisiones para la termoeléctrica).
- Distintos bajo `I_cont`: la díada difiere en el demandado, que es el actor material contra quien se dirige la pretensión. Unirlos sería sobreagregación territorial: exactamente el atajo que la ficha 17 detecta con la alarma "≥2 titulares empresariales distintos".
- **El mismo macroproceso**: sitio funcional compartido (la bahía como sistema respirable y como cuerpo de agua), instrumento compartido (PPDA), coalición demandante fuertemente solapada (habitantes, apoderados y escuelas de Puchuncaví y Quintero), e interdependencia real: el cierre de la fundición cambia lo atribuible y lo exigible a las emisiones remanentes, es decir altera las condiciones probatorias del otro proceso.

**Las crisis de intoxicaciones masivas.** Son el caso decisivo. Sus eventos tienen como objeto **la bahía**, no un proyecto: la atribución de la fuente es, ella misma, objeto de controversia (ficha 5: alta entropía de demandado, predominio de acciones epistémico-procedimentales, disputa sobre el marco). Por lo tanto:
- pertenecen **directamente al macroproceso** y a ningún proceso en exclusiva (ficha 7, pertenencia directa);
- son el ejemplo canónico de por qué el recubrimiento no puede ser una partición: forzar cada documento de la intoxicación a "Fundición" o a "Ventanas II" *inventa una atribución causal que las propias partes disputan*. La partición no es sólo imprecisa aquí: es sustantivamente falsa.
- Y son, además, un proceso contencioso propio: díada ⟨habitantes de la bahía, Estado + conjunto de titulares⟩ por el bien "aire respirable", con vehículos propios (recursos de protección, sumarios sanitarios, PPDA). Lo llamo **proceso de zona de sacrificio**, anclado en `SITIO` funcional, no en proyecto — precisamente el tipo de proceso que la abstención por `llm_proyecto` vacío eliminaría (ficha 18).

**¿"Ventanas cerró el 31 de mayo de 2023" es un cierre?**
Sí, **cierre material** de la Fundición, fechado y verificable. **No** es cierre contencioso, y probablemente tampoco cierre institucional. Los episodios posteriores de fiscalización del cierre, del plan de cierre, de los pasivos ambientales y de los compromisos laborales son eventos:
- del mismo `EXPEDIENTE*` o de expedientes sucesores (continuidad institucional por sucesión, ficha 12b);
- del mismo proceso contencioso (misma díada, mismo bien);
- por lo tanto el estado del proceso tras 31/05/2023 es `activo`, con la instalación en estado `cerrada`.
La formulación correcta en mi ontología es: `cierre_material(instalación=Fundición Ventanas, fecha=2023-05-31, evidencia=Ley 21.546 + eventos de desconexión)` **∧** `cierre_contencioso(díada, bien=aire/salud) = falso`. Un sistema con un solo campo booleano `cerrado` responderá mal a esta pregunta necesariamente, sin importar cuán bueno sea su algoritmo. Este es el argumento más fuerte que tengo a favor de dimensionar el cierre.

## Caso 4 — Estrategia Nacional del Litio (170 documentos)

**Estructura.** Aquí el ancla no es un proyecto: es un `INSTRUMENTO` (ficha 9). El 79,7% de cobertura de `llm_proyecto` es engañosamente alto justo aquí, porque buena parte de los documentos de este caso son de nivel de política y no tienen proyecto — es decir, el faltante de `llm_proyecto` no es aleatorio, está concentrado en este tipo de caso.

**Descomposición:**
- **Macroproceso "litio como recurso estratégico"**: nodo instrumento (Estrategia Nacional del Litio) + conjunto de sitios funcionales {Salar de Atacama, Salar de Maricunga, salares de la región de Atacama/Altoandinos} + procesos ligados.
- **Proceso contencioso 1 — control y renta del Salar de Atacama**: acuerdo Codelco–SQM. Díada: accionistas/Tianqi/SQM vs Codelco/Estado. Bien: control societario y renta del recurso. **Diagnóstico de régimen: controversia económico-institucional, no conflicto socioambiental** por mis criterios (partes no estables en roles demandante/demandado, predominio de acciones procedimentales y corporativas, imposición de costo por vía societaria). Mi ontología lo mantiene en la retícula pero **marca su régimen**, en vez de contarlo como un conflicto socioambiental más — que es lo que haría un pipeline que agrega por palabra clave "litio".
- **Proceso contencioso 2 — consulta indígena en el Salar de Atacama**: díada ⟨comunidades atacameñas / CPA, Estado + Codelco⟩; bien: territorio, agua y derecho a consulta previa (Convenio 169). Vehículos: proceso de consulta, recursos por su validez.
- **Proceso contencioso 3 — Maricunga**: díada distinta (comunidad colla), sitio distinto, aunque el instrumento es el mismo. **No unir con 2**: mismo instrumento y mismo tema, distinto territorio y distintas partes. Es el test de sobreagregación por tema.
- **Procesos 4 y 5 — CEOL / proyecto Blanco / Salar Futuro**: procesos institucionales de habilitación con contención incipiente; algunos serán subprocesos de 2 o 3 según el sitio, otros nodos autónomos.

**Lo que este caso pone a prueba.** (a) Que el macroproceso pueda anclarse en un instrumento y no sólo en un territorio (ficha 7). (b) Que la ontología resista la agregación por tema: "litio" es un tópico de BERTopic y sería, por construcción, un cluster excelente y un proceso terrible. (c) Que la abstención por falta de proyecto no borre el nivel de política: aquí es donde la regla (i) de la ficha 18 falla y hay que activar `proceso_difuso` anclado en instrumento. (d) Que el régimen de disputa (controversia vs conflicto) sea un atributo de tramo: el acuerdo Codelco–SQM y la consulta indígena no son la misma clase de fenómeno y agregarlos produciría una serie temporal sin sentido sociológico.

---

# Respuestas directas a las exigencias teóricas

**Identidad institucional vs contenciosa.** Un solo conjunto de eventos, dos relaciones declaradas sobre él; "proceso" siempre relativo a una relación; el desalineamiento se mide con la matriz `M` y se reporta como hallazgo (índices de fragmentación institucional y de subsunción institucional). Ni dos jerarquías paralelas ni una con la otra como atributo: **una ontología relacional con identidad paramétrica** (ficha 11).

**¿Partición o no?** No es partición. Es un recubrimiento blando, jerarquizado y con aristas tipadas: `H = (V, P, ⊑, T, μ)` sobre eventos, no sobre documentos (ficha 4). Al particionar documentos se pierden las aristas tipadas (bifurcación/fusión), la multipertenencia genuina (crisis de Quintero) y la posibilidad misma de enunciar el desalineamiento institucional/contencioso. Corolario: las métricas de partición (ARI, NMI, pureza) no son válidas para este objeto.

**Latencia en tiempo real.** No. Sólo retrospectiva y sólo en intervalos cerrados a ambos lados. Una declaración de latencia en línea afirma la persistencia de una disputa en un intervalo cuyo cierre no ha ocurrido: es una predicción, y debe presentarse como *hazard de reactivación* con incertidumbre, no como estado. Los intervalos abiertos a la derecha reciben `indeterminado` con tres alternativas explícitas (ficha 15).

**Sesgo de fuente: ¿"no hubo episodios" o "no se cubrió"?**
Es un problema de identificación, no de algoritmo, y **con prensa sola no tiene solución**. La ausencia de cobertura y la ausencia de acontecimiento son observacionalmente equivalentes; ningún modelo sobre el mismo corpus puede separarlas, porque el corpus es la variable que las confunde. Lo que sí se puede hacer, en orden de honestidad decreciente:
1. **Redefinir el estimando.** Declarar que el objeto de inferencia es *la contención mediáticamente visible*, no la contención. Es un objeto legítimo y bien definido, y muchas preguntas sociológicas (agenda pública, ciclos de atención, construcción del problema) se responden mejor con él. Esta es mi recomendación por defecto.
2. **Anclar en datos externos.** Calendarios administrativos (SEA, SMA, Tribunales Ambientales, Poder Judicial) dan la serie de actos institucionales *independiente de la cobertura*. Con ellos, la comparación de series identifica la función de cobertura y el problema se resuelve para la parte institucional del proceso (no para la protesta, que no tiene registro).
3. **Modelar la exposición.** Estimar una línea base de detectabilidad por ⟨región, período, tipo de proyecto⟩ a partir del volumen total del corpus y del número de medios activos, y expresar los conteos como tasas ajustadas. Reduce el sesgo comparativo entre casos, pero **no** identifica la ausencia: sigue siendo un ajuste, no una solución.
4. Lo que **no** se debe hacer: interpretar el silencio como estado del proceso sin marca de censura.
Nota adicional: el sesgo no es sólo de volumen sino de *tipo* — la prensa cubre desproporcionadamente actos decisorios y protestas visibles, y subcubre trámites, prórrogas, adendas y cumplimientos. Eso deforma sistemáticamente la *forma* de los procesos, no sólo su intensidad: los hace parecer más episódicos y más agonísticos de lo que son.

**Dependencia de las columnas `llm_*`.**
Dependen críticamente de `llm_*`:
- `llm_accion` (100%): fichas 2 (evento), 3 (episodio), 5 (régimen), 6 (conflicto), 10 (materia), 13 (cierre), 14 (desencadenante). Es la columna de la que más cuelga la ontología. Su cobertura del 100% es sospechosa: sugiere que no se permitió el nulo, es decir que hay documentos sin acción contenciosa a los que se les asignó una. Si eso es así, hay inflación de eventos concentrada en documentos de comentario, y todas las series de intensidad están sesgadas hacia arriba de forma no uniforme (más en casos muy cubiertos).
- `llm_dte`/`llm_ddo` y sus tipos: fichas 6 (díada), 11 (identidad contenciosa), 16 (discriminación de objeto). Si el LLM nombra como demandado a la autoridad emisora en lugar del titular, la díada extraída es el par procesal y no el par del conflicto → los conflictos empresa-comunidad se subrepresentan y el Estado se convierte en un hub que genera componentes gigantes. Este es el sesgo más peligroso porque **no produce ruido, produce estructura falsa**.
- `llm_proyecto` (79,7%): fichas 4 (`w_proy`), 11, 18. El 20,3% faltante **no es aleatorio**: se concentra en conflictos difusos (bahías, políticas nacionales, consultas territoriales). Si `w_proy` es la señal de mayor peso, la ontología reconstruye bien los conflictos proyecto-céntricos y desintegra los difusos — reproduciendo exactamente el sesgo "ingenieril" que consiste en ver el conflicto donde hay un proyecto evaluable. Mitigación estructural, no paramétrica: nunca usar el proyecto como clave primaria; permitir anclaje alternativo en `SITIO` funcional o `INSTRUMENTO`; y auditar la falta de proyecto cruzada por tipo de lugar y tipo de acción.
- `llm_lugar` (98,5%): ficha 8. Riesgo de que capture la referencia geográfica más disponible al redactor y no el objeto territorial en disputa; por eso lo pondero bajo a propósito.
**Qué pasa si están sistemáticamente sesgadas:** la ontología no se degrada de forma graciosa, se degrada de forma *sesgada*, y eso es peor porque el resultado sigue pareciendo coherente. Mi única defensa interna sin gold standard es el mecanismo (iv) de la ficha 18: la redundancia de cobertura del mismo acto permite estimar la inconsistencia del extractor sin anotación externa. Recomiendo ejecutarlo antes de cualquier otra cosa: es barato y condiciona la interpretación de todo lo demás.

---

# Decisiones teóricas que otro ontólogo competente podría tomar distinto

**1. Unidad mínima = acto, no documento.**
*Alternativa defendible:* el documento como unidad mínima. Argumento a favor: la prensa es el instrumento y el objeto legítimo es la cobertura; el documento es observable sin inferencia, y toda la maquinaria de evaluación estándar (clustering, métricas de partición, anotación) queda disponible. Mi elección tiene un costo real: la correferencia de actos es un paso inferencial adicional, con error propio, y sin fecha del acto está mal identificada. Quien elija documento debe aceptar que su variable dependiente es la atención mediática; yo acepto un paso inferencial extra para no confundir cobertura con acontecimiento.

**2. La relación contenciosa como default para "proceso".**
*Alternativa defendible:* la identidad institucional como default. Ventaja: es verificable contra registros públicos, no exige juicio sobre "el mismo bien en disputa", y es reproducible entre analistas. Mi default contencioso introduce discrecionalidad justo en el punto más delicado (la equivalencia de objetos en disputa, que hoy computo con un proxy circular). Un ontólogo más conservador —y con buenas razones— construiría primero la capa institucional anclada en registros y trataría lo contencioso como hipótesis a superponer.

**3. Bocamina I y II como un solo proceso contencioso.**
*Alternativa defendible:* individuación por objeto material inmediato → dos procesos, porque cada unidad generadora tiene su propia RCA, su propio calendario de cierre y su propia negociación. Mi criterio (mismo bien, misma comunidad, misma empresa → una disputa) subordina la individuación técnica a la sociológica; el criterio contrario tiene la ventaja de no requerir un juicio sobre qué es "el mismo bien". La respuesta cambia el conteo de procesos del corpus de forma no trivial.

**4. Latencia sólo retrospectiva y trivalente.**
*Alternativa defendible:* declarar latencia en línea mediante un modelo de supervivencia con prior de reactivación. Es más útil para cualquier propósito predictivo o de monitoreo, y la objeción epistemológica se responde diciendo que toda clasificación es inferencia. Mi posición es más restrictiva y paga un precio en utilidad: mi sistema deja en `indeterminado` toda la cola derecha del corpus (2024–2026), que es justamente la parte que más interesa a un usuario.

**5. Abstención como clase de primera línea.**
*Alternativa defendible:* asignación forzada con puntaje de confianza. Ventaja: cobertura total y comparabilidad; el usuario filtra por confianza si quiere. Mi objeción es que un puntaje de confianza sobre una asignación forzada invita a usar la asignación e ignorar el puntaje. Pero reconozco que la abstención tiene su propio sesgo (ficha 18, falsación) y que no es la opción neutral que parece.

**6. Macroproceso como nodo de segundo orden.**
*Alternativa defendible:* una sola escala de procesos con un parámetro de resolución, donde el macroproceso es simplemente el mismo objeto a granularidad más gruesa (jerarquía aglomerativa continua). Es más elegante y evita postular dos tipos de entidad. Mi objeción: hay eventos que pertenecen al nivel macro y a ningún proceso (las intoxicaciones de Quintero, la promulgación de la Estrategia del Litio), y en una jerarquía puramente aglomerativa esos eventos tienen que ser asignados a alguna hoja. Postulo dos niveles precisamente para alojarlos.

**7. Controversia como clase separada de conflicto.**
*Alternativa defendible:* un solo continuo de disputa con "grado de indeterminación del marco" como atributo. Más parsimonioso, y probablemente más robusto dada la debilidad de mi medición de controversia (definida negativamente, por ausencia de marcadores de conflicto). Mantengo la distinción porque tratar el acuerdo Codelco–SQM y la consulta indígena de Maricunga como instancias del mismo tipo produce agregados sin sentido; pero es la ficha que más probablemente deba degradarse tras el primer contacto con los datos.

**8. Peso bajo al territorio como señal de identidad.**
*Alternativa defendible:* el territorio como clave primaria de agregación, tal como lo hace buena parte de la literatura sobre conflictos socioambientales (y como sugiere el 98,5% de cobertura de `llm_lugar`). Es el campo más completo y el más estable. Mi decisión de ponderarlo bajo sacrifica cobertura para evitar sobreagregación territorial, y produce más abstenciones.

---

# Lo que mi ontología NO puede representar

**Por límite de la fuente (prensa), irreparable sin otros datos:**
1. **Los conflictos nunca cubiertos.** No existen para el sistema, y su ausencia es indetectable desde el corpus. El sesgo no es de estimación sino de existencia. Los conflictos pequeños, rurales, sin víctimas visibles y sin proyecto emblemático están sistemáticamente fuera.
2. **La distinción entre paz social y silencio mediático.** Ya argumentada; sólo datos administrativos o trabajo de campo la rompen.
3. **La trastienda.** Negociación privada, acuerdos no publicitados, presión regulatoria informal, decisiones de no litigar. Es donde se resuelve mucho de esto y no deja huella en prensa.
4. **La composición interna de las coaliciones.** El demandante llega como string; no puedo representar el conflicto *dentro* del movimiento (comunidades que aceptan compensación vs las que no), que suele ser decisivo.
5. **La intensidad y la escalada.** No hay datos de participación, duración de ocupaciones, represión, detenidos, daños. Puedo contar eventos, no medir escalada.
6. **La subjetividad y los marcos de agravio.** Sin extracción de pretensiones y de framing, sólo tengo tipos de acción. Todo el nivel del *sentido* de la disputa queda fuera.
7. **Las fechas precisas de los actos institucionales.** Hoy sólo fechas de publicación. Toda la temporalidad fina (secuencias, plazos, tiempos de respuesta) es aproximada.
8. **La identidad institucional real.** Sin roles ni números de expediente, `EXPEDIENTE*` es siempre inferido, y con él quedan comprometidas continuidad, cierre y latencia.

**Por límite del diseño ontológico, decisiones que asumo:**
9. **La causalidad.** La retícula registra sucesión, no efecto. No puedo decir que el fallo de 2024 causó los episodios de 2025, sólo que los precedió y que están vinculados.
10. **Los contrafactuales.** No represento el proceso que no ocurrió, ni el conflicto prevenido por un rediseño de proyecto.
11. **El tiempo ecológico-material.** El agotamiento de un acuífero, la acumulación de metales en sedimento, la pérdida progresiva de pesca: procesos sin episodios, que no producen actos y por lo tanto no producen nodos. Mi ontología es una ontología de la *acción*, y por eso ciega a los procesos materiales lentos que son, con frecuencia, el fundamento del conflicto. Es su limitación conceptual más profunda.
12. **La semántica del resultado.** No represento quién ganó. `llm_accion` da el tipo de acto, no su sentido para las partes (una sanción irrisoria y una sanción devastadora son el mismo tipo).
13. **El poder como capacidad, no como acto.** La asimetría estructural entre una comunidad y una transnacional no aparece en ninguna parte del esquema, salvo indirectamente en el tipo de actor. Un grafo de eventos trata simétricamente a partes profundamente asimétricas.
14. **La reflexividad del corpus.** La prensa es participante, no sólo observador: cubrir un conflicto lo modifica. Mi ontología trata la cobertura como medición, y ese supuesto es falso en algún grado que no puedo cuantificar.

# ARQ_A — Tres familias de arquitectura construibles

**Rol:** arquitecto pragmático. Mandato: tres familias rivales, cada una implementable
por una persona en 4–8 meses, sobre CPU o una GPU de consumo, sin datos supervisados
masivos.

**Fecha:** 2026-07-24

---

## 0. Restricciones que atravesarán las tres familias

Antes de diseñar, cinco hechos del corpus que condicionan todo. No son revisión
bibliográfica: son aritmética.

1. **3.742 documentos / 26 años ≈ 144 documentos por año.** Cualquier diseño que
   requiera detectar estructura *dentro* de una rebanada anual trabaja con ~144
   documentos. Esto mata de entrada las arquitecturas de capas temporales densas
   (tensores año × año) y los modelos con parámetros por período.
2. **La distribución de documentos por proceso es zipfiana.** Si hay del orden de
   150–300 procesos reales, la media es 12–25 documentos por proceso, pero la
   *mediana* estará en 2–5. Los cinco casos reservados (Dominga, Ventanas, Bocamina,
   Alto Maipo, Litio) son la cabeza de esa distribución, no su cuerpo. Diseñar
   mirándolos produce sistemas que solo funcionan en la cabeza.
3. **Las columnas LLM son el activo real, no el embedding.** Nombre de proyecto
   (79,7%), lugar (98,5%), díada demandante/demandado, tipo de acción (100%) y
   geo son información *referencial* de baja dimensión. El embedding es información
   *léxica* de alta dimensión. La identidad de un proceso es referencial, no léxica:
   dos noticias sobre Dominga separadas por ocho años pueden no compartir
   vocabulario y sí compartir referente. Los sistemas anteriores fallaron porque
   pidieron a un modelo de tópicos que resolviera un problema de referencia.
4. **La ausencia de noticias no es información sobre el proceso.** Es información
   conjunta sobre el proceso y sobre la política editorial del medio en ese año.
   Ninguna de las tres familias puede separarlas sin un modelo de exposición que
   no tenemos. Consecuencia normativa que impongo a las tres: *el cierre debe ser
   evidencial, nunca inferido del silencio*.
5. **20,3% de documentos sin nombre de proyecto no están distribuidos al azar.**
   Casi con certeza se concentran en 2000–2010, cuando la prensa nombraba menos
   los proyectos y más los lugares. Esto es el riesgo estructural central de este
   corpus y lo señalo en cada familia.

---

# F1. GRAFOS DINÁMICOS / TEMPORALES

## F1.1 Compromiso ontológico

**Un proceso es una cadena de episodios enlazada por aristas de continuidad
fechadas: un subgrafo conexo-en-el-tiempo del grafo de episodios.**

No es una partición de documentos. Es un objeto de segundo orden: el grafo tiene
tres estratos de nodos, y el proceso vive en el tercero.

- **Nodo documento** (3.742): dado, fechado, con embedding.
- **Nodo entidad** (derivado por canonicalización): proyecto, lugar, actor
  demandante, actor demandado, tipo de acción, comuna/provincia/región. Tipado.
  Con intervalos de validez de alias.
- **Nodo episodio** (derivado): haz de documentos co-fechados que comparten firma
  referencial. Es la unidad de agregación mínima.
- **Proceso**: subgrafo del grafo de episodios, específicamente una *cadena*
  (tracklet) construida por asociación de datos.

Propiedades que admite, y por qué esto es la diferencia con F2 y F3:

| Propiedad | ¿Admitida? | Cómo |
|---|---|---|
| Solapamiento | Sí, nativamente | Un documento puede sostener dos episodios; un episodio puede pertenecer a dos cadenas con pesos |
| Anidamiento | Sí, pero como *arista*, no como nivel | Comunidad Leiden a resolución gruesa = macroproceso; arista de contención episodio→comunidad |
| Bifurcación | Sí, de primera clase | Una cadena que se parte en dos: es el caso normal en asociación de datos |
| Fusión | Sí, de primera clase | Dos cadenas que convergen en un episodio compartido |
| Identidad estable entre corridas | **No garantizada** | Es el precio: la identidad es emergente, no declarada |

La ontología de F1 es *relacional y emergente*. Un proceso existe porque hay
aristas que lo sostienen; si las aristas cambian de peso, el proceso cambia de
extensión. Esto es a la vez su virtud (no impone categorías previas) y su vicio
(no hay a qué agarrarse para citar "el proceso Dominga" como el mismo objeto).

## F1.2 Representación del tiempo: decisión y justificación

Descarto capas temporales (multiplex por año) por el hecho 1: 144 documentos por
capa no sostienen detección de comunidades. Descarto también ventanas deslizantes
como representación *primaria*, porque una ventana no puede expresar reactivación
a 6 años.

**Decisión: lista de aristas con marca temporal continua, más un kernel de
decaimiento en la similitud, más una clase de arista explícitamente exenta del
decaimiento.**

- Aristas de *coocurrencia* (dentro de episodio): peso multiplicado por
  `exp(-Δt/τ)` con τ ≈ 45 días. Local, denso, barato.
- Aristas de *continuidad* (entre episodios): **sin decaimiento temporal**, pero
  con Δt como *covariable* de un scorer aprendido. Esta es la decisión de diseño
  que hace posible la reactivación: un salto de 2.500 días no se penaliza por
  ser largo, se penaliza según lo que el scorer haya aprendido de pares
  etiquetados con saltos largos.
- Las capas temporales existen, pero solo como *vista de reporte* (estados
  semestrales para el atlas), nunca como sustrato de inferencia.

## F1.3 Pipeline, etapa por etapa

**E0 — Canonicalización de entidades.**
Entra: columnas LLM crudas. Sale: diccionario de entidades canónicas con variantes,
tipo e intervalos de validez de alias.
Método: bloqueo por tipo + `rapidfuzz` (token_set_ratio) + embedding de la cadena
de entidad + clustering aglomerativo con umbral alto + revisión humana de los
clusters top-N por frecuencia. Los intervalos de validez de alias son el mecanismo
explícito para el cambio de vocabulario en 15 años: `Central Termoeléctrica
Ventanas` / `AES Gener` / `AES Andes` es *una* entidad con tres nombres y fechas
de vigencia distintas.

**E1 — Grafo bipartito documento–entidad.**
Entra: 3.742 docs + diccionario. Sale: bipartito con pesos tipo tf-idf sobre
entidades (una entidad que aparece en 900 documentos informa poco; una que aparece
en 11, mucho).

**E2 — Proyección a grafo documento–documento.**
`s_ij = α·cos(emb_i, emb_j) + β·Jaccard_ponderado(entidades) + γ·k_temporal(Δt)`
Sale: grafo esparso por kNN mutuo (k≈15). α, β, γ fijados por validación en un
conjunto de pares etiquetados (ver F1.7), con β > α por el hecho 3.

**E3 — Detección de episodios.**
Componentes del grafo doc–doc restringido a ventanas de 30–60 días con umbral.
Sale: episodios con fecha inicio/fin, firma referencial, documentos miembros
(**solapables**: un documento sobre Dominga y la Estrategia del Litio sostiene
dos episodios).

**E4 — Grafo de episodios y aristas de continuidad.**
Cuatro tipos de arista, cada uno con peso propio: (a) mismo proyecto canónico;
(b) mismo lugar + mismo demandado; (c) solo semántica; (d) puente por actor
(mismo demandante en lugares distintos). Score de enlace: regresión logística
sobre features `[tipo, Jaccard entidades, cos embeddings era-normalizados, Δt,
compatibilidad de tipo de acción]`, calibrada sobre ~300 pares humanos.

**E5 — Extracción del proceso: asociación de datos, no clustering.**
Esta es la etapa que define la familia. El problema es formalmente *multi-object
tracking*: enlazar detecciones (episodios) en trayectorias (procesos) con función
de gating. Implementación: enlace húngaro/greedy secuencial en orden cronológico
con umbral de gating, o Viterbi si se limita a cadenas simples. Sale: cadenas con
episodios ordenados y pesos de pertenencia.

**E6 — Comunidades y macroprocesos.**
Leiden sobre el grafo de episodios con barrido de resolución. Sale: aristas de
contención cadena→comunidad. El barrido de resolución se reporta completo, no se
elige un valor y se calla.

**E7 — Estados, cierre y latencia.**
Máquina de estados derivada de la cadena: `activo` / `dormido` / `cerrado`.
`cerrado` **solo** con episodio terminal evidencial (RCA rechazada firme, retiro
de proyecto, cierre de faena, sentencia terminal), detectable por tipo de acción.
Ausencia de noticias → `dormido (censurado a la derecha)`. Nunca `cerrado`.

**E8 — Abstención y tipificación.**
Documentos sin episodio sobre umbral, o episodios sin cadena, se emiten como
`no asignado` con código de razón. Capa de reglas de tipo (F1.5).

## F1.4 Identidad, continuidad, reactivación, cierre, abstención, deriva léxica

- **Identidad** (dos documentos del mismo proceso): existe un camino en el grafo
  de episodios entre sus episodios, con score de enlace sobre umbral. Identidad
  transitiva y por tanto vulnerable (ver modo de fallo).
- **Continuidad**: la cadena de E5. Es una hipótesis con score, no un hecho.
- **Reactivación tras años de silencio**: aristas de continuidad sin decaimiento
  temporal (F1.2). Es el mecanismo *diseñado para esto*, y funciona bien cuando
  la firma referencial es fuerte (hay nombre de proyecto canónico). Falla cuando
  la firma es solo lugar.
- **Cierre**: evidencial, E7.
- **Abstención**: estructural, por umbral. **Debilidad honesta de F1: la
  abstención no es una probabilidad, es el resultado de un corte.** No hay
  calibración disponible sin anotación adicional.
- **Deriva léxica 15 años**: tres defensas acumuladas: (i) los alias fechados de
  E0; (ii) β > α, la identidad la carga el referente, no la palabra;
  (iii) embeddings era-normalizados (restar la media móvil del corpus por ventana
  de 3 años antes de coseno) para quitar la deriva léxica global del corpus.

## F1.5 Cómo no confundir conflicto / expediente / episodio / política / territorio

Capa de reglas sobre *features del grafo*, auditable y barata:

- **Episodio**: nivel explícito E3. Duración acotada (semanas). No se promueve a
  proceso si no enlaza. Un episodio suelto se reporta como episodio suelto.
- **Territorio**: es un **nodo de entidad**, jamás una cadena. Regla dura: una
  cadena cuyo *único* tipo de arista de continuidad es (b) *mismo lugar* y que
  carece de proyecto canónico y de díada estable → se etiqueta
  `agregado territorial`, no proceso. Esto es lo que evita que "Puchuncaví"
  aparezca como conflicto.
- **Expediente**: se identifica por composición de tipos de acción. Una subcadena
  con ≥90% de acciones de tipo administrativo/regulatorio (RCA, adenda, DIA,
  reclamación, oficio) es un **atributo** de la cadena, no una cadena hermana.
  Una cadena 100% administrativa y sin ninguna acción contenciosa se etiqueta
  `expediente`, no conflicto.
- **Política pública**: cadena cuyo demandado es actor estatal de escala nacional
  y cuyo tipo de lugar es país / multirregión. Se promueve a **nodo de contención**
  (macroproceso), y los procesos locales se le adjuntan. La Estrategia Nacional
  del Litio *debe* salir aquí, no como conflicto.
- **Conflicto**: cadena con ≥1 acción contenciosa no administrativa + díada
  demandante/demandado identificable + lugar localizado.

## F1.6 MODO DE FALLO CARACTERÍSTICO

**F1 falla por fusión transitiva a través de entidades-hub: el ovillo.**

Mecanismo exacto: nodos de altísimo grado (SEA, Ministerio de Energía, Contraloría,
CODELCO, ENGIE, "Chile", "Región de Antofagasta") crean caminos cortos entre
cadenas que nada tienen que ver. La identidad de F1 es transitiva; basta una arista
espuria para que dos biografías se vuelvan una. El resultado es un
`mega-conflicto de la transición energética` que se come el 60% del corpus y es
sociológicamente vacío.

Y el fallo es **bimodal, controlado por umbral**: si se esparsifica agresivamente
para evitar el ovillo, los procesos se rompen en confeti — Dominga aparece como
siete procesos distintos. Se sintoniza entre el ovillo y el confeti, **y sin gold
standard no hay manera de saber en qué punto se está**. Esto no es un defecto
menor: es el defecto.

Segundo modo, subordinado pero grave: **cambio de identidad acumulativo**
(*identity switch* clásico de tracking). Un enlace erróneo temprano contamina
irreversiblemente el resto de la biografía, y el error es más probable
precisamente en 2000–2010, donde la firma referencial es más pobre. F1 produce
biografías más confiables al final de la serie que al principio, lo que es
exactamente lo contrario de lo que una pregunta procesual necesita.

## F1.7 Coste, dependencias, riesgo, parte más frágil

- **Coste**: trivial. 3.742 nodos documento, ~2.000 episodios. Todo en CPU, minutos.
  El barrido de resolución de Leiden es lo más caro y son segundos por corrida.
- **Dependencias**: `igraph`/`leidenalg`, `rapidfuzz`, `scikit-learn`,
  `networkx`, embeddings ya calculados. Nada exótico, nada con GPU.
- **Riesgo de implementación**: bajo-medio. 4 meses realistas, con margen.
- **Parte más frágil**: **E0, la canonicalización de entidades.** Todo lo demás
  hereda sus errores y no puede corregirlos. Un alias mal resuelto no es un error
  de 1 documento: es una arista de continuidad ausente y por tanto un proceso
  partido en dos, o una arista falsa y dos procesos fusionados.

## F1.8 Mínimo irreductible de anotación humana

1. Revisión del diccionario de alias para las ~300 entidades más frecuentes
   (≈1 semana-persona).
2. **~300 juicios de pares de episodios** (`mismo proceso` / `distinto` /
   `indecidible`), estratificados por Δt, para calibrar el scorer de E4. Este es
   el único requisito no negociable, y es notablemente barato: son pares, no
   procesos completos.
3. Etiquetas de tipo (conflicto/expediente/política/territorio) para ~100 cadenas,
   para validar la capa de reglas de F1.5.

**No requiere gold standard de procesos completos.** Esa es la ventaja
presupuestaria de F1 y es una ventaja real.

---

# F2. JERÁRQUICA MULTINIVEL EXPLÍCITA

## F2.1 Compromiso ontológico

**Un proceso es un nodo en el nivel L2 de un retículo multinivel explícito, y su
identidad está dada por una clave referencial canónica, no por un cluster.**

Formalmente: no un árbol, sino un **DAG de cinco niveles** con pertenencias
blandas. Un documento no tiene *una* asignación, tiene un vector de pertenencias,
una por nivel. Los niveles se conectan por aristas padre-hijo ponderadas, y un
hijo puede tener varios padres.

- **L4 campo temático** (~6–10)
- **L3 macroproceso** (~25–50): descarbonización termoeléctrica, litio,
  hidroelectricidad austral, transmisión, solar del norte…
- **L2 proceso específico** (~150–400): **el nivel que no existe en los sistemas
  actuales**
- **L1 episodio** (~1.000–2.500)
- **L0 documento** (3.742)

Más **dos dimensiones ortogonales** (territorio, tiempo) y **un tipo de objeto
adjunto** (expediente). Que territorio sea dimensión y no nivel es una decisión
ontológica, no cosmética: es lo que impide que un territorio sea confundido con
un proceso.

| Propiedad | ¿Admitida? |
|---|---|
| Solapamiento | Sí, dentro de cada nivel (pertenencia blanda) |
| Anidamiento | Sí, es la relación primitiva; **DAG, no árbol** — un L2 puede tener dos L3 padres |
| Bifurcación | Sí, pero **como evento de escisión de clave**, no como estructura de grafo; hay que registrarlo explícitamente (`L2_a` se escinde en `L2_b`, `L2_c` con fecha) |
| Fusión | Igual: evento de fusión de claves, registrado y fechado |
| Anidamiento estricto | **Rechazado.** Justificación: un conflicto local por una termoeléctrica pertenece simultáneamente a "descarbonización" y a "Quintero-Puchuncaví como zona de sacrificio". Forzar árbol obliga a elegir, y la elección es un artefacto |

La diferencia ontológica con F1: en F1 el proceso es un *subgrafo emergente*; en
F2 es un *objeto declarado y posicionado*. En F2 se puede citar "el proceso
Dominga" y significa lo mismo entre corridas. Eso importa para una tesis.

## F2.2 Cómo resuelve que el nivel intermedio no exista

Diagnóstico: L2 no aparece en los sistemas actuales porque **se le pidió a un
modelo de tópicos**, y los modelos de tópicos individúan por *vocabulario*
mientras L2 se individúa por *referencia*. BERTopic nunca va a separar Dominga de
Cruz Grande: hablan igual. Pero tienen nombre de proyecto distinto y demandado
distinto.

**Solución: algoritmo distinto por nivel, deliberadamente.**

| Transición | Individuación | Algoritmo |
|---|---|---|
| L0→L1 | Tiempo + referencia | Bloqueo referencial + segmentación por *change point* |
| L1→L2 | **Referencia** | Clave compuesta canónica + asignación restringida |
| L2→L3 | **Semántica + perfil** | Aglomerativo sobre perfiles de L2, con solape |
| L3→L4 | Semántica gruesa / a priori | Corte grueso o etiquetas de campo definidas y validadas |

L2 se construye con la clave compuesta
`(proyecto_canónico) | (lugar_canónico + demandado_canónico)`, que **ya existe en
los datos**: proyecto en 79,7%, lugar en 98,5%. El nivel intermedio no hay que
descubrirlo, hay que *reconocerlo*. Esa es toda la tesis de F2.

## F2.3 Pipeline

**E0 — Canonicalización.** Idéntica a F1.E0 (compartible entre familias; es
infraestructura, no arquitectura).

**E1 — Construcción de claves candidatas L2.**
Entra: columnas canonicalizadas. Sale: conjunto de claves con conteo de soporte.
Reglas de fusión/escisión de claves: dos claves se fusionan si comparten proyecto
canónico o si comparten lugar+demandado y sus perfiles temporales y de acción son
compatibles; una clave se escinde si contiene dos subpoblaciones separables por
demandado o por ventana temporal disjunta con firmas de acción distintas.

**E2 — Asignación restringida del 20,3% sin proyecto.**
Entra: documentos sin nombre de proyecto + claves L2. Sale: asignación o
abstención.
Método: kNN sobre embeddings **restringido a claves compatibles en lugar y fecha**
(no búsqueda global — la restricción es lo que hace defendible el paso). Abstención
si el margen entre top-1 y top-2 es pequeño, o si ninguna clave es compatible en
lugar. Esta etapa es la que hay que auditar más duro: es donde se decide si los
años 2000–2010 tienen procesos o no.

**E3 — Segmentación en episodios (L1).**
Entra: documentos por clave L2, ordenados. Sale: episodios.
Método: detección de puntos de cambio (`ruptures`, PELT) sobre una señal 1-D por
clave que combine volumen diario y novedad semántica intra-clave. Barato y legible.

**E4 — Perfiles de L2 y construcción de L3.**
Perfil de cada L2 = concatenación de [embedding medio era-normalizado,
distribución de entidades, perfil temporal, distribución de tipos de acción].
Aglomerativo con enlace promedio + **solape**: un L2 se adjunta a todo L3 cuya
similitud esté dentro de δ del mejor → produce el DAG.

**E5 — L4.** Corte grueso, contrastado contra 6–10 etiquetas de campo definidas
a priori por el investigador. Si el corte grueso y las etiquetas a priori no
coinciden, se reporta la discrepancia; no se fuerza.

**E6 — Coherencia multinivel.**
Las pertenencias de un hijo deben ser consistentes con las del padre. **No** se
plantea una optimización global conjunta (eso destruye el presupuesto): se resuelve
por alternancia iterativa tipo *iterative proportional fitting* — normalizar hacia
arriba, propagar hacia abajo, repetir hasta estabilizar. Es aproximado y es
suficiente.

**E7 — Estados por nivel + tipificación + abstención.**

## F2.4 Identidad, continuidad, reactivación, cierre, abstención, deriva léxica

- **Identidad**: dos documentos son del mismo proceso **si y solo si** mapean a la
  misma clave L2. Explícito, auditable, revisable por un humano en una planilla.
  Esta es la propiedad más valiosa de F2 y la que ninguna otra familia tiene.
- **Continuidad**: propiedad de la clave, no una hipótesis a reconstruir.
- **Reactivación tras años de silencio**: **gratis por construcción.** Un nodo L2
  es una clave, no un cluster; seis años de silencio no lo destruyen. Comparado con
  F1 (necesita una arista de continuidad que cruce el silencio) y F3 (necesita que
  el kernel de latencia lo permita, y no es identificable), esto es una ventaja
  decisiva sobre el requisito más difícil del encargo.
- **Cierre**: evidencial, igual que F1. `dormido` por defecto.
- **Abstención**: **por nivel**, y esto es un rasgo de diseño, no un parche.
  (i) documento no asignable a ningún L2 → se queda en L1 o como documento suelto;
  (ii) L2 no adjuntable a ningún L3 → proceso huérfano, reportado como tal.
- **Deriva léxica**: el impacto es estructuralmente menor que en las otras dos
  familias, porque L2 está anclado en referencia. La deriva solo afecta L2→L3, y
  ahí se mitiga con (a) perfiles dominados por entidades y acciones —temporalmente
  estables— y embeddings como componente secundario, y (b) normalización por época.

## F2.5 Cómo no confundir las cinco cosas

Aquí F2 tiene la respuesta más limpia de las tres, porque la distinción se hace en
el **esquema**, no en un clasificador:

- **Episodio ≠ proceso**: son niveles distintos, L1 y L2. No pueden confundirse
  porque no viven en el mismo lugar del retículo.
- **Territorio ≠ proceso**: territorio es **dimensión ortogonal** (columnas geo),
  no nivel. No existe una operación que convierta un territorio en un L2.
- **Expediente ≠ proceso**: expediente es **objeto adjunto** a un L2 (un L2 tiene
  0..n expedientes, cada uno con fechas y tipo administrativo). Un conflicto y su
  expediente son el mismo L2 con distinta faceta; dos expedientes del mismo
  proyecto no son dos procesos.
- **Política pública ≠ proceso específico**: la política vive en **L3**, con tipo
  `política`, y los L2 se le adjuntan. La Estrategia Nacional del Litio es un L3.
- **Conflicto**: L2 con tipo `conflicto`, que exige díada + acción contenciosa +
  lugar localizado.

Cada uno de los cinco es *un tipo distinto de objeto en el esquema*. La confusión
deja de ser posible por construcción, no por acierto del algoritmo.

## F2.6 MODO DE FALLO CARACTERÍSTICO

**F2 falla por burocratización del nivel intermedio, y falla con sesgo temporal.**

Modo primario: **proliferación de claves casi-duplicadas.** El mismo conflicto
bajo tres variantes de nombre de proyecto y dos grafías de lugar produce cinco
nodos L2 delgados. El recuento de procesos se infla, cada proceso tiene 3
documentos, y el nivel intermedio se vuelve un archivador de fichas en lugar de
un mapa de procesos. Simétricamente, si se afloja el umbral de fusión, L2 colapsa
hacia L3 y el nivel intermedio desaparece otra vez — que es exactamente el
problema que F2 vino a resolver. El significado de L2 queda fijado por el umbral
de fusión, no por el fenómeno.

Modo secundario y **más peligroso para esta tesis**: el 20,3% sin nombre de
proyecto se concentra en los años tempranos. Si la asignación restringida (E2)
falla ahí, **el nivel intermedio queda estructuralmente sesgado contra el pasado**:
2000–2010 aparece como una época sin procesos específicos, solo con campos
temáticos difusos, y 2015–2026 aparece llena de procesos nítidos. Un lector
ingenuo leería eso como un hallazgo sobre la intensificación del conflicto
socioambiental en Chile. Sería un artefacto de la práctica periodística de nombrar
proyectos. Este es el fallo que hay que instrumentar y reportar desde el día uno.

## F2.7 Coste, dependencias, riesgo, parte más frágil

- **Coste**: bajo. Todo CPU, minutos a horas.
- **Dependencias**: `rapidfuzz`, `scikit-learn`, `ruptures`, `igraph`,
  `pandas`. Ninguna GPU.
- **Riesgo de implementación**: **medio, y el riesgo no es técnico sino de
  presupuesto humano.** La curación del diccionario de claves puede crecer sin
  techo. Exige un límite duro fijado antes de empezar (por ejemplo: 400 claves
  curadas o 3 semanas-persona, lo que llegue primero) y una regla de qué hacer con
  lo no curado (queda como abstención explícita, no se adivina).
- **Parte más frágil**: E2, la asignación restringida del 20,3% sin proyecto.
  Es donde se decide la validez de la mitad temprana de la serie temporal.

## F2.8 Mínimo irreductible de anotación humana

**F2 tiene el piso de anotación más alto de las tres. Hay que decirlo, no
esconderlo.**

1. Curación del diccionario de claves L2 para cubrir ~90% de los documentos:
   realistamente 200–400 entradas, 2–4 semanas-persona. Esto *es*
   cuasi-anotación, aunque no sea etiquetado documento a documento.
2. ~200 documentos adjudicados a mano para validar y calibrar E2.
3. Las 6–10 etiquetas de campo L4 (barato).
4. Revisión de ~100 nodos L2 para el tipo (conflicto/expediente/política/agregado).

A cambio: no requiere gold standard de procesos, porque el diccionario curado
*es* la estructura, y su curación es inspeccionable y discutible en una planilla.
Se paga anotación y se compra interpretabilidad.

---

# F3. PROBABILÍSTICA / BAYESIANA GENERATIVA

## F3.1 Compromiso ontológico

**Un proceso es una entidad latente con tiempo de nacimiento, tiempo de muerte y
un trío de distribuciones de emisión (semántica, referencial, temporal). Los
documentos son extracciones de una mezcla sobre los procesos vivos en su fecha.**

Formalmente: un **proceso de puntos marcado**. Procesos nacen según un proceso de
conteo; cada proceso `k` tiene `b_k`, `d_k`, una intensidad no homogénea `λ_k(t)`
de producción noticiosa, una emisión referencial (Dirichlet-multinomial sobre
proyecto/lugar/actores/acción) y una emisión semántica (von Mises-Fisher sobre
embeddings normalizados) con deriva.

| Propiedad | ¿Admitida? |
|---|---|
| Número desconocido de procesos | Sí, es su razón de ser |
| Nacimiento y muerte | Sí en el modelo. **No identificables en los datos** (ver F3.4) |
| Latencia | Sí, nativa: kernel de Hawkes de cola pesada |
| Solapamiento real | **No.** Y esto es su límite ontológico decisivo |
| Ambigüedad | Sí, y mejor que nadie: posterior por documento |
| Bifurcación / fusión | Solo como muerte + nacimientos. Torpe; exige movimientos transdimensionales |

**La distinción ontológica crucial:** F3 admite *incertidumbre* sobre la
pertenencia, pero no *multiplicidad* de pertenencia. Un documento que trata
genuinamente de dos procesos a la vez no se modela como perteneciente a dos: se
modela como un documento del que no sabemos a cuál pertenece. Son cosas
distintas y F3 las confunde por construcción. F1 y F2 no.

En compensación, F3 es la única de las tres donde **el episodio no es un nivel
sino una cantidad derivada**: un episodio es un conjunto de excursión de la
intensidad posterior `λ_k(t)` sobre un umbral. Es el tratamiento más elegante de
"episodio" de las tres familias y sale gratis del modelo.

## F3.2 El modelo, en versión construible

- **Número de procesos**: **no** un Proceso de Dirichlet con muestreador
  nonparamétrico. Recomiendo **mezcla sobreparametrizada finita con Dirichlet
  esparso** (`K_max ≈ 300`, concentración `α ≈ 1/K_max`): las componentes
  sobrantes se vacían y `K` queda estimado de hecho. Mucho más fácil de ajustar,
  de diagnosticar y de depurar. Es la decisión pragmática que hace la familia
  viable en 8 meses.
- **Nacimiento / muerte**: `b_k ~ Uniforme(rango del corpus)`,
  `duración ~ Weibull` con parámetros *compartidos jerárquicamente*.
- **Intensidad**: `λ_k(t)` autoexcitada tipo Hawkes con kernel de cola pesada
  dentro de `[b_k, d_k]`. Esto genera *burstiness* y, sin necesidad de muerte,
  genera **reactivación**: un kernel de cola pesada permite un salto de años entre
  racimos de excitación.
- **Emisión semántica**: `vMF(μ_k, κ_k)` sobre embeddings normalizados, con
  `μ_k(t)` como caminata aleatoria sobre la esfera de concentración alta →
  **manejo nativo de la deriva de vocabulario en 15 años, la mejor propiedad
  de F3**. Más un **efecto de época global** compartido, restado antes de la
  emisión, para no confundir deriva del corpus con deriva del proceso.
- **Emisión referencial**: Dirichlet-multinomial sobre la tupla de entidades.
- **Sesgo de medio**: factor `θ_m` por medio, para absorber política editorial.
- **Componente de fondo**: una componente de `κ` muy bajo que absorbe documentos
  fuera de proceso → **abstención = probabilidad posterior de la componente de
  fondo, o entropía del posterior de asignación.** Es abstención genuinamente
  probabilística, la segunda mejor propiedad de F3 y algo que ni F1 ni F2 pueden
  ofrecer.
- **Inferencia**: Gibbs colapsado para las asignaciones + Metropolis/slice para
  `b_k`, `d_k` y los parámetros de Hawkes. En NumPyro/JAX, o Gibbs a mano en
  NumPy. `3.742 × 300 × 10.000` iteraciones: minutos-horas en CPU, minutos en la
  GPU de consumo. **El coste de F3 no son los FLOPs, es la depuración.**

## F3.3 Pipeline

**E0** Canonicalización (compartida). → tupla de entidades por documento.
**E1** Reducción de embeddings a 20–40 dimensiones por PCA. **Obligatorio**, ver
F3.4.
**E2** Estimación del efecto de época global (media móvil del corpus) y resta.
**E3** Especificación del modelo + elicitación documentada de priors de duración
y latencia con el experto de dominio.
**E4** Inferencia: múltiples cadenas, distintas semillas.
**E5** Post-procesamiento de *label switching*: alineamiento de componentes entre
cadenas (matching húngaro sobre `μ_k` y soporte temporal). Si no alinean, se
reporta la no-alineación como resultado.
**E6** Productos: `p(proceso | documento)`, `λ_k(t)` posterior, conjuntos de
excursión (= episodios), intervalos creíbles de `b_k` y `d_k`, tasa de abstención.
**E7** Variable de *clase* `z_k` (F3.5).

## F3.4 Identificabilidad con 3.742 documentos: la respuesta honesta

El encargo pide que diga si esto es posible o si estoy pidiendo lo imposible.
**Respuesta: parcialmente identificable, y las partes no identificables son
justamente las que motivaron la familia.**

**Aritmética.** 3.742 documentos entre ~150–300 procesos plausibles = 12–25 por
proceso de media, mediana 2–5. Un modelo con `b_k`, `d_k`, parámetros de kernel de
Hawkes, `μ_k` de 384 dimensiones, `κ_k`, y deriva de `μ_k`, pide del orden de
`D+6` parámetros por componente. **Con 3 documentos no se estima una media de 384
dimensiones más una deriva más un kernel autoexcitado.** Sin mitigaciones, esto es
pedir lo imposible y hay que decirlo así.

**Lo que sí es identificable:** la estructura gruesa de la mezcla —del orden de
20–60 componentes bien poblados—, sus medias vMF y su soporte temporal grueso. Es
decir: F3 sin mitigaciones converge a *un modelo de tópicos con conciencia
temporal*. Útil, pero no es lo que se le pidió.

**Lo que NO es identificable, y por qué no lo arregla más muestreo:**

1. **`d_k`, el tiempo de muerte.** La ausencia de documentos está confundida con
   la ausencia de cobertura. `d_k` bajo y `λ_k` bajo producen la misma
   verosimilitud. Sin un modelo de exposición —que no tenemos— `d_k` se estima
   desde el prior, no desde los datos. **Consecuencia: cualquier afirmación de
   "cierre de proceso" que salga de F3 es una afirmación sobre el prior.**
2. **"Un proceso con 5 años de latencia" vs. "dos procesos".** Esta es *exactamente*
   la dirección plana de la verosimilitud. La decisión la toma la cola del kernel
   de Hawkes, es decir, un hiperparámetro. Y es la pregunta central del proyecto.
3. **Deriva de `μ_k` vs. magnitud de `κ_k`**: débilmente identificados con 10–100
   documentos por proceso.
4. **`θ_m`, sesgo de medio**: identificado solo si el mismo proceso es cubierto por
   varios medios. Cierto para los 5 casos célebres, falso para la cola.

**Tres mitigaciones que la vuelven defendible** (y sin las cuales no debe
construirse):
- (i) reducir embeddings a 20–40 dimensiones antes de vMF;
- (ii) **encogimiento jerárquico**: `κ`, duración y parámetros del kernel
  compartidos entre procesos con *partial pooling*, de modo que la cola preste
  fuerza a la cabeza;
- (iii) **poner la verosimilitud referencial al mando**: la tupla de entidades es
  de baja dimensión y altamente informativa; que ella cargue la identidad y los
  embeddings solo suavicen. (Nótese que esto es reconocer, dentro de F3, la misma
  intuición que estructura F2.)

Con las tres, F3 es identificable en la cabeza de la distribución (~30–60
procesos) y es prior puro en la cola. **Eso es un resultado aceptable si se
reporta así, e inaceptable si se presenta como un mapa completo de procesos.**

## F3.5 Cómo no confundir las cinco cosas

Vía **priors estructurados y variable de clase latente**: `z_k ∈ {conflicto,
expediente, política, agregado territorial}` con priors específicos de clase sobre
duración, regularidad, tipo de lugar y mezcla de tipos de acción.

Evaluación honesta de cuánto funciona:
- **Política pública**: se separa bien. Firma inconfundible (larga, nacional,
  tipo de lugar = país, demandado estatal).
- **Territorio**: se separa razonablemente vía tipo de lugar y ausencia de díada
  estable.
- **Episodio**: el mejor de los tres tratamientos — conjunto de excursión de
  `λ_k(t)`, no un nivel *ad hoc*.
- **Expediente vs. conflicto**: **mayormente falla en la cola.** Coexisten en los
  mismos documentos y comparten emisión referencial; sin más datos por proceso la
  clase no se identifica. F3 es la más débil de las tres en este punto.

## F3.6 MODO DE FALLO CARACTERÍSTICO

**F3 falla teniendo razón: produce un posterior bien calibrado e inútil.**

Mecanismo: masa repartida entre muchas componentes, ningún documento asignado con
confianza, tasa de abstención del 40–60%, e intervalos creíbles de `b_k` y `d_k`
de varios años de ancho. El modelo informa honestamente su ignorancia donde el
investigador necesita una decisión. Y el fallo es **seductor**: la verosimilitud
fuera de muestra y las curvas de calibración se ven bien mientras el producto
sustantivo es inservible. Es el modo de fallo más difícil de detectar de los tres,
porque todas las métricas internas dicen que el modelo está sano.

Segundo modo, y el peligroso para una tesis: **el prior de duración fabrica
muertes, y las muertes fabricadas se leen como hallazgo de cierre de procesos.**
Un hiperparámetro se convierte en una afirmación sociológica sobre la desmovilización
del conflicto socioambiental chileno. Dado el punto 1 de F3.4, esto no es un riesgo
hipotético: es el comportamiento esperado por defecto.

Tercer modo: *label switching* / inestabilidad de componentes entre cadenas. "El
mismo proceso" no tiene identidad estable entre corridas y por tanto no se puede
citar. Es el opuesto exacto de la fortaleza de F2.

## F3.7 Coste, dependencias, riesgo, parte más frágil

- **Coste**: el más alto de los tres, pero absolutamente factible: horas en CPU,
  minutos en GPU de consumo con JAX. El coste real es tiempo humano de depuración
  de un muestreador.
- **Dependencias**: NumPyro/JAX (o Gibbs propio en NumPy), `scipy`. La `vMF` en
  dimensión reducida está bien condicionada; en 384 dimensiones no.
- **Riesgo de implementación**: **alto.** Es la familia con mayor probabilidad de
  consumir 8 meses y entregar un modelo que corre y cuyo output nadie puede
  defender. Los movimientos de nacimiento-muerte y el ajuste conjunto de Hawkes
  son donde se pierden los meses.
- **Parte más frágil**: la componente de latencia/Hawkes junto con los movimientos
  transdimensionales de nacimiento y muerte. Y no es frágil solo en el código: es
  frágil en la inferencia, por F3.4 punto 2.

## F3.8 Mínimo irreductible de anotación humana

En principio el más bajo (es no supervisado). En la práctica exige tres cosas y
las tres son obligatorias:

1. **Conjunto de calibración: ~200–300 documentos con juicios humanos de
   `mismo proceso` / `distinto` / `indecidible`.** Sin esto, la incertidumbre del
   modelo es infalsificable, y un posterior infalsificable no es una virtud.
2. **Elicitación documentada de los priors de duración y latencia** con el
   experto. Esto es anotación del prior, y es ineludible: los resultados de
   cierre y latencia dependen de ella más que de los datos.
3. Revisión de ~50 procesos de la cabeza para la variable de clase `z_k`.

---

# 4. Tabla comparativa

| Dimensión | F1 Grafos dinámicos | F2 Jerárquica multinivel | F3 Bayesiana generativa |
|---|---|---|---|
| **Proceso =** | Cadena de episodios: subgrafo conexo-en-el-tiempo | Nodo L2 en un DAG de 5 niveles, identidad por clave referencial | Entidad latente con nacimiento, muerte y emisiones |
| **Identidad** | Emergente y transitiva | **Declarada y auditable** | Posterior, inestable entre corridas |
| **Solapamiento real** | Sí, nativo | Sí, por nivel | **No** (solo ambigüedad) |
| **Anidamiento** | Como arista de contención | **Relación primitiva, DAG** | Ausente |
| **Bifurcación / fusión** | **Nativas** | Eventos registrados y fechados | Torpes (muerte + nacimientos) |
| **Reactivación tras años** | Aristas sin decaimiento; buena si hay proyecto | **Gratis por construcción** | Kernel de cola pesada; **no identificable** |
| **Cierre** | Evidencial (impuesto) | Evidencial (impuesto) | Del prior, no de los datos |
| **Abstención** | Umbral (no calibrada) | Por nivel, explícita | **Probabilística genuina** |
| **Deriva léxica 15 años** | Alias fechados + β>α + era-normalización | Menor por anclaje referencial | **Nativa (deriva de μ_k)** |
| **Episodio** | Nivel derivado (ventanas) | Nivel L1 (change points) | **Conjunto de excursión de λ_k** (el más elegante) |
| **Distingue las 5 confusiones** | Reglas sobre features del grafo | **Por esquema: tipos distintos de objeto** | Priors por clase; falla expediente/conflicto |
| **Modo de fallo** | **Ovillo por hubs / confeti**; cambio de identidad acumulativo, peor en 2000-2010 | **Burocratización de claves**; sesgo estructural contra el pasado | **Posterior correcto e inútil**; el prior fabrica cierres |
| **Coste cómputo** | Trivial (CPU, minutos) | Bajo (CPU, minutos-horas) | Medio (horas CPU / minutos GPU) |
| **Riesgo de implementación** | Bajo-medio | Medio (presupuesto humano) | **Alto** |
| **Parte más frágil** | Canonicalización E0 | Asignación del 20,3% sin proyecto | Latencia/Hawkes + nacimiento-muerte |
| **Piso de anotación** | **~300 pares + 300 alias + 100 tipos (el más bajo)** | 200-400 claves curadas + 200 docs (**el más alto**) | 250 pares de calibración + elicitación de priors |
| **Meses estimados** | 4 | 5-6 | 7-8, con riesgo de no cerrar |
| **¿Citable en una tesis?** | Con dificultad (identidad inestable) | **Sí** | No sin capa de estabilización |

---

# 5. Cuál elegiría yo y por qué

**Elegiría F2, la jerárquica multinivel explícita, como columna vertebral.**

Cuatro razones, en orden de peso:

1. **El diagnóstico y el diseño coinciden.** El agujero documentado del proyecto es
   la ausencia del nivel intermedio. F2 es la única familia que hace de ese nivel
   un objeto de primera clase, y lo hace por la vía correcta: reconociendo que L2
   se individúa por *referencia* y no por *vocabulario*, razón exacta por la cual
   ningún modelo de tópicos —BERTopic, FASTopic, ECRTM, RollingBERT— podía
   encontrarlo. F1 y F3 vuelven a pedirle el nivel intermedio a un procedimiento de
   agrupamiento; F2 lo lee de las columnas LLM, donde ya está.

2. **Resuelve gratis el requisito más difícil.** La reactivación tras años de
   silencio es lo que hace fracasar a los sistemas de este tipo. En F2 no se
   reconstruye: un nodo L2 es una clave y sobrevive al silencio sin hacer nada. En
   F1 hay que pagarla con aristas de continuidad calibradas; en F3 cae de lleno en
   la dirección no identificable de la verosimilitud.

3. **Identidad citable.** Una tesis necesita poder decir "el proceso Dominga" y que
   signifique lo mismo en el capítulo 3 y en el capítulo 5, y entre corridas del
   pipeline. F2 lo da; F1 y F3 no, y en F3 esto es estructural.

4. **Las cinco confusiones se resuelven en el esquema, no en un clasificador.**
   Territorio como dimensión, expediente como objeto adjunto, política en L3,
   episodio en L1, conflicto en L2 con requisitos. La confusión deja de ser posible
   en lugar de ser evitada por acierto.

**Lo que estoy pagando, dicho sin adornos:** el piso de anotación más alto de las
tres (2–4 semanas-persona de curación de claves), y un modo de fallo con sesgo
temporal que puede leerse como hallazgo sustantivo. Ambos son manejables *si se
instrumentan desde el día uno*; ninguno se arregla después.

**Complemento, no alternativa:** F1 es baratísima (4 meses, todo CPU, piso de
anotación mínimo) y aporta lo que F2 no tiene —bifurcación, fusión y relaciones
entre procesos— sobre los mismos nodos L2 ya construidos. F1 como capa relacional
encima de F2 cuesta poco y agrega mucho. F3 no debe construirse completa; su
componente de abstención probabilística aplicada solo a la cabeza (~40 procesos)
es un instrumento de auditoría valioso y un mal backbone.

## 5.1 Condición empírica que me haría cambiar de opinión

Dos condiciones de refutación, chequeables antes de comprometer meses. Ambas deben
evaluarse **sin usar los 5 casos reservados** (Dominga, Ventanas, Bocamina, Alto
Maipo, Litio), incluida la curación del diccionario, que debe hacerse a ciegas
respecto de ellos.

**Refutación 1 — la clave no individúa.** En una muestra estratificada por década
de ~200 documentos con juicio humano de `mismo proceso`:
- si **más del 25%** de los pares que el humano declara del mismo proceso caen en
  claves L2 distintas, **o**
- si en el estrato 2000–2010 falta el nombre de proyecto en más del 50% de los
  documentos **y** la asignación restringida (E2) concuerda con el juicio humano
  por debajo de ~0,70,

entonces el nivel intermedio **no es recuperable por referencia** en este corpus, y
el compromiso ontológico de F2 es falso para estos datos. En ese caso cambio a
**F1**, donde la identidad es emergente del grafo en lugar de declarada por una
clave, y acepto su modo de fallo (ovillo/confeti) como el menor de los males.

**Refutación 2 — el presupuesto de anotación revienta.** Si un pilotaje de una
semana muestra que cubrir el 90% de los documentos exige **más de ~600 claves
curadas**, el piso de anotación de F2 excede el presupuesto de una persona en
4–8 meses. En ese caso también gano más con **F1**, que con ~300 juicios de pares
llega a un producto defendible.

**Lo que NO me haría cambiar de opinión**, para dejarlo por escrito: que F3
produzca mejor verosimilitud fuera de muestra, mejor calibración o mejores métricas
de coherencia. Por F3.4 y F3.6, esas métricas pueden mejorar mientras el output
sustantivo empeora, y ese desacople es precisamente el modo de fallo de F3. La
métrica que decide entre estas familias no es una verosimilitud: es si el nivel
intermedio existe, es estable y es citable.

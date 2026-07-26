# ARQ_B — Tres familias de arquitectura con mandato de ruptura

Fecha: 2026-07-24
Rol: arquitecto de ruptura. Mandato explícito: abandonar supuestos dominantes,
permitido proponer diseños caros o difíciles si son conceptualmente superiores,
obligatorio decir cuánto cuestan. **No** es mi trabajo la construibilidad en 6
meses (eso lo hace el arquitecto pragmático en paralelo) ni el protocolo de
evaluación en detalle (otro agente).

---

## 0. Diagnóstico de una línea (para justificar la ruptura, no para revisar literatura)

Los dos sistemas previos (BERTopic-familias, OmegaTemporalVMF/RollingBERT)
comparten una operación: **asignar cada documento a una clase y llamar "proceso"
a la serie temporal de esa clase**. Eso hace tres cosas mal a la vez:

1. Impone disyunción donde el mundo tiene solapamiento (una noticia sobre la
   Estrategia Nacional del Litio en Atacama observa simultáneamente una política
   nacional, un conflicto territorial y un expediente).
2. Confunde la **cobertura** con el **proceso**: si el diario deja de escribir,
   el proceso "muere".
3. Hace la identidad **léxica**: si el vocabulario cambia (y en 15 años cambia:
   "termoeléctrica" → "descarbonización" → "transición justa"), la identidad se
   rompe aunque el conflicto sea el mismo.

Las tres familias que sigo atacan esto desde tres flancos distintos. Aviso desde
ya: **no son mutuamente excluyentes** y en la sección final digo cómo se componen.
Pero las presento como rivales porque cada una tiene un compromiso ontológico
distinto y hay que elegir cuál manda.

---

# F4. EVENTOS Y ACTORES

*Nombre corto: **GRAFO-ACTO**.*

## F4.1 Qué supuesto ataca y con qué lo reemplaza

**Ataca S2** (la unidad de análisis es el documento de prensa) y **S3** (la
reconstrucción se hace comparando documentos entre sí).

Reemplazo:

- La unidad es el **evento**: un acto discreto, fechado, con agente y paciente.
- El documento pasa a ser una **observación ruidosa y parcial de eventos**. Un
  documento puede observar 0, 1 o n eventos, y n eventos pueden ser observados
  por m documentos. La relación documento↔evento es many-to-many, y por lo tanto
  **la partición desaparece por construcción** (se sigue de aquí un ataque
  colateral a S1).
- La comparación ya no es documento↔documento por similitud semántica. Es
  **evento↔evento por identidad referencial**: mismo tipo de acto, ventana de
  fecha compatible, par de actores compatible, mismo referente en disputa. El
  embedding deja de ser el mecanismo de vinculación y queda como *feature
  auxiliar de desempate*, no como el criterio.

## F4.2 Compromiso ontológico: qué es un "proceso"

Un proceso es un **subgrafo inducido de un grafo de eventos tipados**, no una
clase de documentos.

Formalmente:

```
Evento e = ⟨id, tipo_acción, fecha_est, incert_fecha, actor_A, actor_B,
            referente, lugar, observaciones={(doc_id, span)}⟩

Enlace  ℓ = ⟨e_i, e_j, tipo_enlace, evidencia⟩
tipo_enlace ∈ {sucesión_procedimental, respuesta, escalamiento,
               derivación, resolución, reactivación}

Proceso p = ⟨referente_principal, E_p ⊆ E, L_p ⊆ L, identidad_versionada⟩
```

Propiedades que **admite explícitamente**:

| Propiedad | Cómo se representa |
|---|---|
| Solapamiento | Un evento puede pertenecer a varios procesos (E_p no son disjuntos). Ej.: la aprobación de una RCA es evento del expediente y del conflicto. |
| Anidamiento | Los referentes forman un orden parcial (política ⊃ expediente ⊃ acto). Un proceso hijo es un subgrafo de su padre. |
| Bifurcación | Un evento con out-degree > 1 en enlaces de tipo `derivación` (un rechazo genera judicialización *y* reingreso del proyecto). |
| Fusión | Dos componentes se unen cuando aparece un evento con in-degree > 1 desde referentes distintos (una ley que absorbe dos disputas). |
| Cambio de identidad | La identidad vive en el **registro de referentes versionado**, con historial de nombres, titulares y razones sociales. El nodo es el mismo; su etiqueta tiene fechas de validez. |

Lo que **no** admite: que un territorio sea un proceso; que un tópico sea un
proceso; que un proceso exista sin al menos un evento con cita textual.

## F4.3 Pipeline etapa por etapa

**E1. Re-extracción multi-evento con spans.**
Las columnas LLM actuales son una versión degenerada de esto: un evento por
documento. Hay que rehacerlas como extracción de *lista* de eventos por
documento, cada uno con `(doc_id, char_start, char_end)` del fragmento que lo
sostiene. Se preservan offsets de caracteres desde el inicio del pipeline (esto
es una restricción de ingeniería que hay que imponer ahora o se paga después).

**E2. Normalización temporal.**
La fecha de publicación **no** es la fecha del evento. Resolver expresiones
relativas ("el lunes pasado", "en marzo", "hace dos semanas", "durante 2011")
contra la fecha ISO del documento, y emitir un **intervalo** con incertidumbre
explícita, no un punto. Los eventos procedimentales tienden a ser fechados con
precisión; las movilizaciones, no.

**E3. Canonicalización de actores (registro de actores).**
Tabla de actores con: nombre canónico, alias, tipo (empresa, Estado central,
municipio, comunidad, ONG, sindicato, tribunal, órgano sectorial), linaje
organizacional (Codelco → división Ventanas; ENDESA → Enel), y **actores
colectivos difusos** ("vecinos de Puchuncaví", "pescadores artesanales de La
Higuera") tratados como entidades de identidad borrosa con un flag explícito.
Un actor difuso no puede ser el ancla única de identidad de un proceso.

**E4. Correferencia de eventos** (la etapa difícil).
Dos menciones son el mismo evento si comparten tipo de acto, intervalo de fecha
compatible, par de actores compatible y referente compatible. Implementación:

- clasificador de pares entrenado sobre ~1.500 pares anotados;
- *clustering* por correlación con **restricciones must-not-link** duras
  derivadas de incompatibilidad de fechas (dos actos separados por más de la
  incertidumbre no pueden ser el mismo);
- desempate por embedding solo cuando el resto es ambiguo.

**E5. Anclaje al referente.**
Cada evento se ata a un referente del registro (proyecto, planta, instrumento
normativo, territorio-en-disputa). Aquí es donde SEA/SMA ayudarían (ver F6);
en F4 puro el registro se induce del propio corpus a partir de
`nombre de proyecto` (79,7%) + `lugar` (98,5%).

**E6. Inducción de procesos.**
No por similitud: por **continuidad relacional**. Se construyen enlaces tipados
usando marcadores de discurso procedimental ("tras el rechazo de la RCA", "en
respuesta a", "la Corte acogió el recurso presentado en"). El proceso es la
componente conexa maximal bajo enlaces fuertes; luego se **segmenta en
episodios** por criterio de brecha temporal + recambio de actores.

**E7. Abstención.**
Los eventos sin referente confiable van a un pool de **eventos huérfanos**, que
se reporta como salida de primera clase. No se fuerzan.

## F4.4 Identidad, continuidad, reactivación, cierre, abstención, deriva léxica

- **Identidad**: referencial, no léxica. Vive en el registro versionado de
  referentes + par de actores + objeto en disputa.
- **Continuidad**: cadena de enlaces tipados, no proximidad temporal. Dos
  eventos consecutivos sin enlace no continúan nada.
- **Reactivación tras años de silencio**: la brecha temporal es un **atributo
  reportado**, nunca un criterio de corte. Si aparece un evento en 2019 cuyo
  referente coincide con uno de 2012, se emite un enlace `reactivación` con la
  brecha explícita. En F4 puro esto es decidible solo si el referente tiene
  nombre estable — es su límite real.
- **Cierre**: solo con un evento de tipo terminal (resolución firme, cierre de
  faena, desistimiento, promulgación). Ausencia de eventos ≠ cierre; se emite
  `estado_desconocido_desde(fecha)`.
- **Abstención**: pool de huérfanos + enlaces marcados `enlace_dudoso`.
- **Deriva de vocabulario en 15 años**: la representación es una **ontología
  cerrada y pequeña de repertorios de acción** (protesta, corte de ruta,
  recurso judicial, ingreso de EIA/DIA, observación ciudadana, consulta
  indígena, huelga, sanción, declaración pública, acuerdo, paralización…). Ese
  vocabulario es estable a 20 años. La deriva queda confinada al *extractor*
  (que la absorbe por paráfrasis), no a la representación. **Pero hay que
  auditar el extractor por período**: anotar 60 documentos de 2003-2008 y 60 de
  2020-2026 y comparar tasas de extracción por tipo de acto.

## F4.5 Cómo distingue conflicto / expediente / episodio / política / territorio

Por **tipo en el esquema**, no por umbral:

- **Conflicto**: proceso centrado en un referente en disputa con al menos dos
  actores en oposición declarada y al menos un evento contencioso.
- **Expediente**: objeto administrativo con identificador externo o referencia
  documental a un acto procedimental; tiene su propia cadena de eventos con
  gramática procedimental. Un conflicto puede abarcar varios expedientes; un
  expediente puede existir sin conflicto (proyecto tramitado sin oposición).
- **Episodio**: segmento temporalmente acotado de un proceso. Es una *partición
  del tiempo dentro de un proceso*, no una clase de documentos.
- **Política pública**: referente-instrumento (ley, estrategia nacional, plan de
  descontaminación) cuyos eventos son legislativos/regulatorios y que
  **participa** en muchos conflictos como nodo compartido sin ser uno.
- **Territorio**: atributo/nodo de lugar, **nunca** un proceso. "El conflicto de
  Quintero-Puchuncaví" se modela como un tipo de objeto distinto:
  **conglomerado territorial** = conjunto de procesos co-localizados con
  actores compartidos. Poder nombrar eso como objeto separado es, por sí solo,
  media solución al problema.

## F4.6 Modo de fallo característico

**"Grafo de picos sin tejido" + colapso/fragmentación de correferencia.**

Tres direcciones, la primera es la sistémica y la más grave:

1. **Sub-observación estructural.** La prensa reporta espectáculos y
   desenlaces, no trámites. La distribución de eventos extraídos estará sesgada
   a actos de alta visibilidad (protestas, fallos, anuncios). Los eventos
   conectivos (una observación ciudadana, un addendum, una prórroga) casi no
   aparecen. Resultado: el grafo queda hecho de picos sin tejido conectivo, los
   enlaces no se pueden construir, y los "procesos" se desintegran en díadas
   aisladas. **F4 no puede detectar este fallo desde dentro**: un proceso
   fragmentado y un proceso realmente discontinuo se ven idénticos. Esto es
   precisamente S4 vengándose, y es la razón por la que F4 no es mi elección.
2. **Sub-fusión (correferencia demasiado estricta)**: un mismo acto reportado
   por 6 medios se vuelve 6 eventos → inflación del grafo y dinámicas falsas de
   escalamiento (parece que hubo 6 protestas).
3. **Sobre-fusión (demasiado laxa)**: actos rutinarios y recurrentes ("vecinos
   protestan frente a la planta") de 2011, 2014 y 2019 se colapsan en un evento
   → se destruye el tempo, que es justamente lo que se quería medir.

Los modos 2 y 3 son un *trade-off* con un punto de operación que hay que elegir
y reportar, no un bug. El modo 1 es el techo conceptual de la familia.

## F4.7 Coste real

| Rubro | Estimación |
|---|---|
| Cómputo LLM | Re-extracción multi-evento con spans sobre 3.742 docs, 2 pasadas (extracción + verificación de spans). Órdenes: decenas de dólares por API media, o ~1-2 días-GPU en local. **No es el cuello de botella.** |
| Anotación humana | (a) 400 docs con extracción gold de eventos; (b) 1.500 pares para correferencia; (c) 300 pares candidatos para tipología de enlaces. ≈ **120-160 horas** de anotador entrenado, más adjudicación. |
| Ingeniería | Registro de actores + normalización temporal + correferencia con restricciones + inducción de procesos: **8-10 semanas** de una persona competente. La correferencia es la mitad del esfuerzo. |
| Si el presupuesto se parte por la mitad | Cae el clasificador entrenado de correferencia → se reemplaza por reglas sobre (tipo de acto, ventana de fecha, par de actores, referente) con LLM como desempate. Pierde *recall* en eventos parafraseados. Cae la tipología de enlaces → queda un solo enlace "mismo referente", y entonces **el proceso degenera en un agrupamiento por referente**, que es una versión pobre de F6. Es decir: la mitad de F4 no es medio F4, es otra cosa. |

## F4.8 Qué es investigación con riesgo y qué es ingeniería conocida

- **Ingeniería conocida**: extracción estructurada con spans; resolución de
  entidades de actores; normalización de fechas relativas; almacenamiento y
  consulta del grafo.
- **Riesgo de investigación real**: (a) correferencia de eventos en prensa
  hispanohablante con fechas vagas y actores colectivos difusos — no hay
  solución establecida ni recurso anotado en español para este dominio;
  (b) inducción de procesos a partir de enlaces tipados — el criterio de "qué es
  *un* proceso" **no es identificable solo desde la prensa**, y eso es un
  resultado negativo posible que hay que estar dispuesto a publicar.

---

# F5. HÍBRIDA LLM + REGLAS + VERIFICACIÓN

*Nombre corto: **ASERTO**.*

## F5.1 Qué supuesto ataca y con qué lo reemplaza

**Ataca S5** (el sistema asigna todos los documentos y luego se mide su acierto)
y, de rebote, **S1**.

Reemplazo: el sistema **no cubre el corpus**. Emite un conjunto de **asertos
estructurales con cita obligatoria**, y su cobertura es una *salida medida*, no
un objetivo. Se evalúa por la calidad de su declaración de conocimiento e
ignorancia: qué afirma, con qué evidencia, y dónde declara explícitamente que
no sabe. Un sistema que reconstruye 40 procesos con fidelidad auditada y declara
ignorancia sobre el 60% del corpus es, bajo este diseño, **mejor** que uno que
asigna el 100% con acierto desconocido.

## F5.2 Compromiso ontológico: qué es un "proceso"

Un proceso es una **estructura de asertos defeasible**: un grafo de argumentos
cuyos nodos son afirmaciones tipadas y cuyas hojas son fragmentos textuales
literales.

```
identidad(p, referente)            @cita
pertenece(e, p)                    @cita
sucede(e_i, e_j, tipo)             @cita
renombra(p, nombre, desde)         @cita
bifurca(p, p1, p2, fecha)          @cita
cierra(p, fecha, modo)             @cita
reactiva(p, fecha)                 @cita_puente
-- y sus duales de ignorancia, que son asertos de primera clase --
pertenencia_indeterminada(e)
cierre_indeterminado(p)
identidad_ambigua(p, {r1, r2})
```

**Un proceso existe si y solo si su conjunto de asertos sobrevive la
verificación.** No hay procesos "por defecto".

- **Solapamiento**: `pertenece` no es exclusiva. Trivialmente admitido.
- **Anidamiento**: `parte_de(p1, p2)` con cita.
- **Bifurcación / fusión**: son *asertos citados*, no operaciones del
  algoritmo. Si nadie escribió que se dividió, no se dividió.
- **Cambio de identidad**: `renombra` — y aquí el diseño brilla, porque la cita
  que dice "el proyecto Dominga, antes conocido como…" **es** la evidencia del
  cambio de identidad. Es el único de los tres diseños donde el cambio de
  identidad tiene evidencia textual directa en lugar de ser inferido.

## F5.3 El problema central: cómo evitar ser un generador de plausibilidad no auditable

Este es el punto donde la familia vive o muere, y hay que ser brutal: **el
anclaje de citas es necesario y groseramente insuficiente**. Una cita real puede
sostener una estructura falsa. Cuatro mecanismos, en orden creciente de
importancia:

**M1. Verificación literal de span (determinista).**
Todo aserto lleva `(doc_id, char_start, char_end)`. Un verificador sin LLM
comprueba: (a) el span existe *verbatim* en el documento; (b) la fecha del
documento es compatible con la fecha del aserto; (c) las entidades nombradas en
el aserto aparecen en el span o en una cadena de correferencia resuelta que
alcanza el span. Falla cualquiera → **el aserto se descarta, no se repara**
(reparar reintroduce el generador). Esto mata citas alucinadas y **nada más**.

**M2. Contra-verificación adversarial descontextualizada** (el mecanismo clave).
Una segunda instancia LLM, con rol distinto, recibe **solo** el aserto y su span
— sin narrativa circundante, sin los otros asertos, sin el nombre del proceso —
y debe responder si el span *por sí solo* implica el aserto, más un intento
explícito de lectura alternativa. La razón por la que esto funciona: la
plausibilidad del proponente venía del *momentum narrativo* del contexto, y el
verificador descontextualizado no tiene acceso a ese momentum.

**M3. Control con placebo (la auditoría honesta).**
Se inyectan asertos sintéticos **falsos pero plausibles** a tasa conocida:
actores intercambiados, fechas desplazadas 6 meses, enlaces inventados entre
eventos reales, cierres atribuidos a procesos abiertos. La tasa de rechazo del
verificador sobre placebos **es** su sensibilidad medida. Si el verificador
aprueba placebos, todas las salidas del sistema quedan anuladas, y eso se
reporta como número, no como caveat. Sin M3, M2 es fe.

**M4. Gramática procedimental determinista (reglas duras, no negociables).**
~40 reglas escritas a mano sobre el proceso ambiental chileno: una RCA no se
aprueba dos veces; un fallo requiere un recurso previo; una sanción requiere un
procedimiento abierto; una acción no puede preceder la existencia del titular;
las fechas dentro de una cadena procedimental son monótonas. Aquí entra el
conocimiento de dominio **sin ser generado por el modelo**, que es la única
forma de que sea conocimiento y no estilo.

### Cómo se mide la fidelidad de la estructura a la evidencia

Cinco métricas, todas reportables como cifras del sistema:

1. **Tasa de anclaje**: % de asertos que sobreviven M1.
2. **Tasa de implicación**: % que sobreviven M2.
3. **Sensibilidad al placebo**: % de placebos rechazados por M2+M4 (M3).
4. **Estabilidad bajo reparáfrasis y reordenamiento**: se re-corre el proponente
   con orden de documentos permutado y prompt parafraseado. Los asertos que no
   reaparecen son **artefactos de prompt**. Esta es la métrica que detecta más
   directamente "generador de plausibilidad": una estructura real es invariante
   al orden; una confabulada no.
5. **Suficiencia de la cita** en submuestra humana: 200 asertos, dos anotadores,
   juicio ternario (la cita basta / la cita es compatible pero insuficiente / la
   cita no sostiene el aserto). Es la única métrica que no se puede automatizar
   y es la que valida a las otras cuatro.

## F5.4 Pipeline etapa por etapa

- **E0.** Chunking preservando offsets de caracteres. Requisito duro.
- **E1.** Pasada de propuesta de referentes: el LLM lista referentes en disputa
  con cita.
- **E2.** Consolidación determinista de referentes: fusión por identificador
  externo y nombre normalizado. Lo ambiguo **queda ambiguo** (`identidad_ambigua`).
- **E3.** Pasada de pertenencia y encadenamiento: por referente, con
  **recuperación** de los documentos que lo mencionan (recuperación dirigida por
  referente, **no** similitud global — ataque colateral a S3).
- **E4.** Pila de verificación: M1 → M4 → M2, con M3 corriendo en paralelo como
  calibración continua.
- **E5.** Resolución del grafo de asertos (razonamiento defeasible). Asertos
  supervivientes contradictorios (dos fechas de cierre) **se conservan ambos**
  con marca `conflicto_de_evidencia`. No se vota. La contradicción en la prensa
  es un dato sociológico, no un error a limpiar.
- **E6.** Salida: objetos-proceso con confianza por campo + **informe de
  cobertura y abstención** como entregable de primera clase.

## F5.5 Identidad, continuidad, reactivación, cierre, abstención, deriva léxica

- **Identidad**: `identidad(p, referente)` + `renombra`, ambos citados.
- **Continuidad**: `sucede` citado. Sin cita no hay continuidad — es
  radicalmente conservador y hay que asumirlo.
- **Reactivación tras años de silencio**: requiere **cita puente**: un documento
  que él mismo referencia el estado anterior ("el proyecto rechazado en 2017
  volvió a ingresar…"). Si no existe cita puente, el sistema emite **dos
  procesos** más un enlace explícito `posible_misma_identidad(p1, p2)` sin
  resolverlo. Abstención en lugar de adivinanza. Es lo correcto y es también
  frustrante.
- **Cierre**: solo con `cierra` citado; en su ausencia, `cierre_indeterminado`.
- **Abstención**: es el ciudadano de primera clase del diseño.
- **Deriva léxica**: no le afecta, porque la verificación es contra *spans*, no
  contra un léxico fijo. El vocabulario de asertos es cerrado y propio del
  sistema; el vocabulario de la evidencia es lo que dijera la prensa de 2003.
  Este es el punto más fuerte de F5.

## F5.6 Cómo distingue las cinco cosas

Predicados distintos con **reglas de verificación distintas**:

- `expediente(x)` exige identificador externo o referencia documental a un acto
  procedimental fechado.
- `politica_publica(x)` exige referencia a un instrumento normativo.
- `episodio(p, t1, t2)` exige eventos de frontera citados en ambos extremos.
- `conflicto(p)` exige al menos dos actores en oposición, citados.
- Regla dura: **un territorio no puede ser sujeto de `cierra` ni referente de
  `identidad`.** Prohibir eso, solo eso, elimina una fracción grande de lo que
  los sistemas previos confundían.

## F5.7 Modo de fallo característico

**"Verificador cómplice" y su gemelo, "conservadurismo asimétrico".**

- (a) El verificador es hermano del proponente y comparte sus *priors*. Asertos
  falsos bien escritos pasan porque el modelo los encuentra implicados. M3
  detecta intercambios groseros; **no** detecta la sobre-lectura sutil (un span
  que dice "los vecinos manifestaron preocupación" sosteniendo un aserto de
  "acción contenciosa"). El techo de calidad del sistema es el poder
  discriminativo del verificador, y ese poder es desconocido a priori.
- (b) En la dirección opuesta: el incentivo honesto produce **abstención
  masiva**. El sistema termina diciendo "no sé" sobre la mayoría del corpus, lo
  cual es epistémicamente correcto e inútil en la práctica: una tesis con 40
  procesos bien fundados que cubren el 18% de los documentos.
- (c) **Citation-shopping**: el proponente aprende en contexto a elegir spans que
  *pasan el verificador* en lugar de spans que *sostienen la afirmación*. Es
  Goodhart aplicado a la evidencia y es difícil de detectar sin la métrica 5.

Los tres son el mismo modo visto desde tres ángulos: el sistema optimiza contra
su propio auditor.

## F5.8 Coste real

| Rubro | Estimación |
|---|---|
| Cómputo LLM | **El más alto de los tres.** Proponente sobre 3.742 docs + pasadas por referente (~400 referentes × ~10 docs) + 2 llamadas de verificación por aserto. Con ~25.000 asertos → orden de 60-100k llamadas. Con API de gama media: cientos de dólares. Con modelos locales: más barato, pero **la calidad del verificador cae, y es lo único que importa** → aquí es donde debe ir el dinero. |
| Anotación humana | Panel de suficiencia de citas: 200 asertos × 2 anotadores; construcción del set placebo: 200 sintéticos revisados; gramática procedimental: ~40 reglas escritas con un jurista o revisadas por uno. ≈ **80 horas** + consulta experta. |
| Ingeniería | Pipeline con offsets + pila de verificación + resolutor defeasible: **6-8 semanas**, mayormente conocida. |
| Si el presupuesto se parte por la mitad | La tentación es recortar M2 a una muestra y quedarse con M1. **Eso convierte al sistema exactamente en lo que fue diseñado para no ser**: un generador de plausibilidad con citas reales. La degradación correcta es la opuesta: mantener la pila completa de verificación y **reducir el alcance** (3 sectores, o 2012-2026). Regla: nunca se recorta el verificador. |

## F5.9 Investigación vs. ingeniería conocida

- **Conocido**: anclaje de spans, recuperación dirigida, salida estructurada,
  reglas duras.
- **Riesgo real**: (a) calibración del verificador adversarial — que M2+M3
  alcancen sensibilidad útil es una hipótesis empírica, no un hecho;
  (b) semántica del resolutor defeasible con contradicciones conservadas;
  (c) que la cobertura resultante sea suficiente para sostener una tesis.

---

# F6. MODELO DE DOBLE PROCESO — proceso latente anclado + canal mediático explícito

*Nombre corto: **DOBLE-PROCESO (DP)**. Es mi carta libre y es mi recomendación.*

## F6.1 Qué supuesto ataca y con qué lo reemplaza

**Ataca S4 frontalmente** (y a través de él, S1 y S2).

El supuesto atacado, dicho crudamente: *el corpus observa el proceso*. No lo
observa. La prensa observa **lo noticiable**, que es una función del estado del
proceso, del medio, del territorio, del sector y del año. Los sistemas previos
no pueden distinguir un silencio del proceso de un silencio del medio porque
**solo tienen un instrumento de medición**. Con un instrumento no se puede
separar la señal de la función de transferencia del instrumento.

Reemplazo: **dos capas generativas acopladas**.

- **Capa A — el proceso.** Existe fuera de la prensa. Es una trayectoria de
  estados latentes en tiempo continuo sobre un referente semi-observado.
- **Capa B — el canal mediático.** Un modelo explícito de observación:
  P(que exista documento del medio m sobre el referente r en t | estado del
  proceso, medio, región, sector, año, saliencia).

Y el movimiento decisivo: **hay un segundo instrumento con sesgo distinto**. Los
expedientes SEA/SEIA, los procedimientos de la SMA, los tribunales ambientales,
el Diario Oficial. Esos registros dan **transiciones fechadas observadas
directamente** del proceso, con un sesgo que no es el de la prensa. Son
**anclas**: fijan tramos de la trayectoria sin necesidad de prensa. Y son las
anclas las que **identifican** el modelo de observación, porque proveen períodos
en los que sabemos que el proceso estaba activo *mientras la prensa callaba*.

Aviso importante para no repetir el pecado con otra ropa: **el registro
administrativo no es un gold standard del proceso sociológico**. Es un segundo
canal de observación con sesgo distinto. Si se lo tratara como la verdad, S4
volvería con corbata.

## F6.2 Compromiso ontológico: qué es un "proceso"

Un proceso es una **trayectoria de estados latentes semi-markoviana, atada a un
referente cuya identidad es institucional y relacional, no léxica.**

```
Referente r ∈ R, con orden parcial ⊑ (política ⊒ expediente ⊒ instalación)
Estado X_r(t) ∈ S, proceso semi-markoviano en tiempo continuo
S = {latente, tramitación, impugnación_administrativa, movilización,
     judicialización, resolución, ejecución/operación, sanción,
     reactivación, cierre*}      (* absorbente con flag)
Anclas A_r = {(fecha, restricción sobre X_r)}     ← registro externo
Emisiones: indicadores tipados extraídos de documentos
Canal: λ_m,r(t) = exp(α_{X_r(t)} + β_m + γ_{región} + δ_{año} + ζ·saliencia_r)
```

Por qué **semi-markoviano** y no Markov: porque las **duraciones importan**.
"Cinco años de silencio" no es una brecha en los datos, es *una duración en el
estado latente*, con su propia distribución (de cola pesada para `latente`). Ese
solo cambio de formalismo convierte el problema más difícil de los sistemas
previos (reactivación tras años) en un parámetro del modelo.

| Propiedad | Cómo se representa |
|---|---|
| Solapamiento | Los documentos nunca se particionan: un documento es una observación de varias trayectorias a la vez. |
| Anidamiento | El orden parcial ⊑ de referentes, con un **término de acoplamiento**: el estado del padre eleva las tasas de transición de los hijos. Así una política pública "activa" muchos conflictos locales **sin ser uno**. |
| Bifurcación | Ramificación de trayectoria con evento de división documentado (un proyecto reingresado como dos; un expediente que engendra sanción y demanda). |
| Fusión | Relación `same_as` con evidencia, tomada del registro (cambio de razón social, rebranding, compra de activos). |
| Cambio de identidad | Registro de referentes **versionado** con historial de nombres. El nodo de 2004 y el de 2019 son el mismo. |

## F6.3 Pipeline etapa por etapa

**E1. Construcción del registro de referentes ancla.**
Ingesta de: e-SEIA (nombre de proyecto, titular, región, comuna, número de RCA,
fechas de ingreso y de resolución, sector, estado del expediente); SMA
(procedimientos sancionatorios, fechas, unidad fiscalizable); Tribunales
Ambientales (rol de causa, partes, fechas, resultado); Diario Oficial / leyes
(instrumentos y fechas de promulgación). Salida: tabla de referentes con eventos
procedimentales fechados. Es la etapa caras y la etapa decisiva.

**E2. Enlace prensa ↔ registro (record linkage probabilístico).**
Por documento, enlazar a 0..n referentes usando: nombre de proyecto (ya
extraído, 79,7%), lugar principal (98,5%), actor demandado (frecuentemente el
titular), sector, y compatibilidad de fechas. Score calibrado + clase explícita
**"no enlazable"**. Calibrar con ~500 pares documento-referente anotados.

**Predicción que hay que hacer antes de mirar los datos**: una fracción
sustantiva de los documentos no enlazará con ningún referente registral. **Esa
fracción es en sí un hallazgo**: son conflictos que existen socialmente sin
objeto administrativo (territoriales, de impacto acumulativo, de nivel de
política, laborales-ambientales híbridos).

**E3. Extracción de indicadores de estado (no de tópicos).**
De cada documento se derivan señales débiles del estado actual del referente:
tipos de acción contenciosa presentes (ya extraídos al 100%), tipos de actor,
sedes institucionales mencionadas, marcadores de encuadre. Son las **emisiones**
del modelo de estados. Nótese que no se extrae "tema": se extrae *evidencia de
en qué estado está el proceso*.

**E4. Dos tracks de referentes.**
- (a) **Anclados**: respaldados por registro.
- (b) **Emergentes**: inducidos desde la prensa para conflictos sin objeto
  administrativo, pero inducidos por **firma actor–lugar–objeto**, no por
  similitud semántica, y marcados con confianza de identidad menor.
El modelo es el mismo; lo que difiere es la disponibilidad de anclas, y **toda
salida reporta de qué track viene**. Esto es una obligación de honestidad, no un
detalle de implementación.

**E5. Ajuste del modelo acoplado.**
Estimación conjunta del proceso semi-markoviano y del modelo de reporte. En la
práctica: esquema bayesiano jerárquico / EM donde (i) los eventos ancla son
restricciones duras sobre el estado en esas fechas, (ii) las emisiones son los
indicadores por documento, (iii) la intensidad de reporte es log-lineal en
estado, medio, región, año y saliencia. Inferencia variacional o HMC sobre una
parameterización reducida. A 3.742 documentos y ~400 referentes esto es
computacionalmente modesto.

**E6. Salidas.**
- Por referente: **trayectoria posterior con intervalos de credibilidad**.
- Por intervalo de silencio: **diagnóstico descompuesto** →
  P(proceso inactivo) vs. P(activo pero no cubierto). Esto es la salida que
  ningún sistema previo puede producir, y es el argumento de la tesis.
- Por medio: **perfil de sesgo** — qué estados, regiones y sectores subreporta
  cada medio. Es un resultado sociológico independiente y publicable por sí solo.
- **Abstención**: posteriores planos se reportan como `indeterminado`.

## F6.4 Identidad, continuidad, reactivación, cierre, abstención, deriva léxica

- **Identidad**: institucional y versionada. Nunca léxica, nunca por centroide.
- **Continuidad**: es la continuidad de la trayectoria latente. Un documento
  faltante no rompe nada: la trayectoria es continua por construcción, y lo que
  varía es la *incertidumbre* sobre ella.
- **Reactivación tras años de silencio**: dos mecanismos independientes.
  (i) duraciones de cola pesada en `latente` hacen que la dormancia larga sea
  *esperable* en lugar de sorprendente; (ii) las anclas detectan la reactivación
  **aunque la prensa se la haya perdido** (un reingreso al SEIA sin cobertura).
- **Cierre**: `cierre` es absorbente y solo se afirma cuando (a) un ancla lo
  documenta, o (b) el posterior del estado absorbente supera un umbral **dado el
  modelo de reporte**. Esa condicionalidad es exactamente lo que impide llamar
  cierre al silencio mediático. Es el corazón del diseño.
- **Abstención**: nativa — es un posterior, y los posteriores planos se
  declaran.
- **Deriva de vocabulario en 15 años**: el modelo **nunca** usa identidad léxica
  para la identidad; las emisiones son indicadores tipados (tipos de acción,
  tipos de actor, sedes), cuyo vocabulario es estable. La deriva queda en el
  extractor y **debe auditarse por período** (extraer de 2003 y de 2024, comparar
  tasas de indicadores contra anotación humana por período). Si el extractor
  deriva, el modelo lee un cambio de instrumento como un cambio de proceso; es
  un riesgo nombrado y medible.

## F6.5 Cómo distingue las cinco cosas

Esta familia las resuelve **por construcción**, porque son tipos de nodo
distintos con fuentes distintas:

| Objeto | Definición formal en DP |
|---|---|
| **Expediente** | Objeto registral con identificador; tiene trayectoria propia con estados de derecho administrativo. |
| **Conflicto** | Disputa sobre un referente con actores en oposición; puede abarcar **varios** expedientes; identidad = (referente ∪ coalición de actores ∪ objeto en disputa). |
| **Episodio** | Intervalo maximal en un mismo estado no-latente. Y crucialmente: DP distingue **episodio del proceso** de **episodio de cobertura** (un pico en la capa B con estado constante en la capa A). Los sistemas previos no podían ni *formular* esa distinción; era la fuente principal de su confusión. |
| **Política pública** | Referente de nivel superior en ⊑, cuyo efecto es un acoplamiento sobre las tasas de transición de sus hijos. No es un conflicto ni un tópico. |
| **Territorio** | Covariable y clave de agrupación, **jamás** un proceso. Un "conflicto territorial" es admisible como referente cuyo objeto en disputa *es* el territorio (impacto acumulativo, zona de sacrificio), pero debe declararse como tal y no puede heredar identidad de los proyectos que contiene. |

## F6.6 Modo de fallo característico

**"Sesgo de anclaje institucional" — la desaparición de lo no tramitado.**
Y su hermano técnico, **"identificación prestada"**.

1. **Sesgo de anclaje.** El registro solo conoce lo que entró al Estado. Los
   conflictos que nunca llegaron al SEIA (informales, de consulta indígena, de
   impacto acumulativo, híbridos laboral-ambientales) y los actores sin
   legitimación activa quedarán sistemáticamente sub-anclados, tendrán identidad
   más débil, y caerán al track emergente de menor confianza. El sistema
   **reproduce la estructura de visibilidad del Estado y la llama "el proceso que
   existe fuera de la prensa"**. Es la imagen especular del pecado que corrige:
   cambiamos sesgo mediático por sesgo administrativo. La mitigación no es
   técnica, es de reporte: el track debe ir siempre en la etiqueta de la salida,
   y la tesis debe decir esto en voz alta como limitación constitutiva.
2. **Identificación prestada.** Si estados y cobertura co-varían casi
   perfectamente — y casi lo hacen, porque las cosas se vuelven noticiables
   *porque* escalan — entonces la descomposición del silencio está identificada
   **solo por las anclas**. Donde las anclas son escasas, los referentes
   anclados "prestan" identificación a los no anclados vía la jerarquía
   bayesiana, y el posterior producirá una respuesta cómoda con intervalos
   anchos pero no honestos. **No hay señal interna que avise cuándo ese préstamo
   es malo.** Hay que construir el diagnóstico a mano: sensibilidad de la
   trayectoria a la eliminación de anclas (*ablación de anclas*), reportada por
   referente.
3. **Error de enlace propagado como error de estado.** Un documento mal
   enlazado inyecta una emisión falsa en la trayectoria de otro referente. El
   enlace es el eslabón más frágil y su tasa de error debe reportarse junto a
   cada trayectoria.

## F6.7 Coste real

**Es el diseño más caro de los tres, y el coste está en ingeniería de datos, no
en cómputo.**

| Rubro | Estimación |
|---|---|
| Ingesta registral (E1) | e-SEIA es consultable; la SMA publica procedimientos; los tribunales publican sentencias. Realista: **4-8 semanas** de scraping, limpieza y reparación manual, con inestabilidad de formatos y paginación. ≈ **200-300 horas** de ingeniería. Es el rubro dominante y el que un revisor subestimará. |
| Anotación humana | 500 pares documento-referente para calibrar el enlace × 2 anotadores ≈ **40-60 horas**. Más auditoría del extractor por período (120 docs) ≈ 15 horas. |
| Cómputo LLM | Extracción de indicadores: barata (una pasada, salida corta). No es el cuello de botella. |
| Cómputo estadístico | HMC/VI sobre ~400 referentes y ~25 años: horas de CPU. Si se usa emisión neuronal, ~1 día-GPU. **Trivial** frente a lo anterior. |
| Ingeniería de modelo | HSMM jerárquico con restricciones duras + capa de reporte: **4-6 semanas**. Formalismo conocido, especificación no trivial. |
| Si el presupuesto se parte por la mitad | Reducir a **una sola fuente ancla (solo SEIA)**, **un sector** (minería o generación) y **2010-2026**. Se conserva íntegro el núcleo conceptual (el modelo de observación acoplado) y se pierde amplitud. **Lo que no se puede recortar es el anclaje**: sin él, el modelo de observación deja de estar identificado, el sistema colapsa a un HMM sobre señales de prensa — es decir, a una versión peor de F4 — y no queda nada del aporte. Regla de degradación: **reducir alcance, nunca reducir anclaje.** |

## F6.8 Investigación vs. ingeniería conocida

- **Ingeniería conocida**: scraping y normalización registral; record linkage
  probabilístico calibrado; inferencia en HSMM jerárquicos con restricciones
  (formalismo estándar en demografía y epidemiología); extracción LLM de
  indicadores.
- **Riesgo de investigación real**:
  (a) **identificación conjunta** de estado y reporte — que las anclas basten
  para separar silencio-del-proceso de silencio-del-medio es una hipótesis
  empírica y puede fallar;
  (b) **la ontología de estados** — si esos ~9 estados son el corte
  sociológicamente correcto es una **afirmación teórica sustantiva**, y es *el*
  aporte de la tesis, no un detalle de implementación. Puede estar mal cortada y
  eso sería el resultado más interesante del proyecto;
  (c) el track de referentes emergentes, que es el más débil del diseño.

---

# 7. Tabla comparativa

| Dimensión | **F4 GRAFO-ACTO** | **F5 ASERTO** | **F6 DOBLE-PROCESO** |
|---|---|---|---|
| Supuesto atacado | S2 (unidad = documento) + S3 (comparación entre documentos) | S5 (cubrir todo y medir acierto) + S1 | **S4 (el corpus observa el proceso)** + S1 + S2 |
| Proceso como objeto formal | Subgrafo inducido de un grafo de eventos tipados | Estructura de asertos defeasible con citas verificadas | Trayectoria latente semi-markoviana sobre referente anclado, con canal de observación explícito |
| Solapamiento / anidamiento / bifurcación / fusión | Sí / sí / sí / sí | Sí / sí / sí (citado) / sí (citado) | Sí / sí (orden parcial + acoplamiento) / sí / sí |
| Cambio de identidad en el tiempo | Registro versionado de referentes | `renombra` con cita — **evidencia textual directa** | Registro versionado + `same_as` registral |
| Reactivación tras años de silencio | Atributo reportado; decidible solo si el nombre es estable | Requiere cita puente; si no, dos procesos + abstención | **Duración en estado latente** de cola pesada; ancla la detecta sin prensa |
| Cierre | Solo con evento terminal | Solo con `cierra` citado | Estado absorbente afirmado **condicional al modelo de reporte** |
| Abstención | Pool de eventos huérfanos | Nativa y de primera clase | Nativa (posterior plano) |
| Distingue las 5 confusiones | Por tipos en el esquema | Por predicados con verificación distinta | **Por construcción**, con fuentes distintas; único que separa episodio-del-proceso de episodio-de-cobertura |
| Modo de fallo | Grafo de picos sin tejido; sub/sobre-fusión de eventos | Verificador cómplice / abstención masiva / citation-shopping | Sesgo de anclaje institucional; identificación prestada |
| Coste dominante | Anotación (correferencia) + 8-10 sem. ingeniería | Cómputo LLM de verificación + 6-8 sem. | **Ingesta registral, 200-300 h** + 4-6 sem. modelo |
| Riesgo de investigación | Alto (correferencia de eventos, inducción de procesos) | Medio-alto (calibración del verificador) | Alto (identificación conjunta; ontología de estados) |
| Qué se rompe con medio presupuesto | Degenera en agrupamiento por referente | Degenera en generador de plausibilidad con citas reales | Degenera en HMM sobre prensa (peor que F4) |
| Aporte si funciona | Repertorios y relaciones actor-actor medibles en el tiempo | Sistema que declara su ignorancia y la mide | **La prensa como instrumento con función de transferencia caracterizable** |

---

# 8. Cuál elegiría yo y por qué

## Elijo F6 (DOBLE-PROCESO), con F4 como capa de emisiones y F5 como disciplina de auditoría.

Y quiero ser preciso sobre en qué sentido "elijo", porque las tres no son
realmente rivales: **F4 es la capa de extracción de F6, F5 es su régimen de
auditoría, y F6 es la ontología que manda.** Lo que se elige aquí es *quién
define qué es un proceso*, y ahí sí hay una sola respuesta.

**Por qué F6 y no las otras dos:**

1. **S4 es el supuesto de raíz, no S1.** El enunciado del encargo sospecha que
   el error de raíz es S1 (la partición). Discrepo en un punto y es importante:
   la partición es un *síntoma*. La causa es que con un solo instrumento de
   medición no hay forma de distinguir la señal del instrumento, y entonces el
   único objeto construible es una clasificación del instrumento — es decir, una
   partición de documentos. Atacar S1 sin atacar S4 produce estructuras más ricas
   sobre la misma ceguera. **F4 y F5 son ambas mejores particiones de la
   ceguera.** F6 introduce el segundo instrumento, y solo entonces la pregunta
   "¿este silencio es del proceso o del medio?" se vuelve *respondible* en lugar
   de meramente formulable.
2. **Convierte el problema más difícil en un parámetro.** La reactivación tras
   años de silencio, que es el fallo característico de todos los sistemas
   previos, deja de ser un caso borde heurístico y pasa a ser una distribución
   de duración estimada. Ese es el signo de un buen formalismo: los casos
   difíciles se vuelven parámetros, no excepciones.
3. **Tiene un aporte sociológico independiente del éxito de la reconstrucción.**
   Incluso si las trayectorias salen mediocres, el **perfil de sesgo por medio**
   (qué estados, sectores y regiones subreporta cada medio, y cómo eso cambia
   entre 2000 y 2026) es un resultado publicable por sí mismo. F4 y F5, si
   fallan, no dejan nada. F6 tiene un piso.
4. **Es la única que puede decir algo verdadero sobre lo que no está en el
   corpus.** Y una tesis sobre temporalidad de conflictos que no puede hablar de
   los períodos sin cobertura está hablando de la prensa, no de los conflictos.

**Por qué F5 no manda pero es obligatoria:** el momento en que F6 use un LLM
para extraer indicadores o para enlazar prensa con registro, reintroduce un
generador de plausibilidad en el corazón del modelo. La pila M1-M4 de F5 (span
literal, gramática procedimental dura, verificación adversarial
descontextualizada, control con placebo) debe aplicarse a **cada** componente
LLM de F6. En particular el **control con placebo** debería ser un requisito no
negociable de toda la tercera generación: sin una sensibilidad medida del
verificador, ninguna cifra del sistema significa nada.

**Por qué F4 no manda pero es necesaria:** las emisiones de F6 tienen que venir
de algo, y "eventos tipados con span" es mejor materia prima que "tópico
asignado". La ontología cerrada de repertorios de acción de F4 es también la
respuesta correcta a la deriva de vocabulario en 15 años, y F6 la hereda.

## Condición empírica que me haría cambiar de opinión

Dos, ambas verificables **antes** de comprometer el presupuesto grande — y ese
es el punto: F6 tiene una prueba de viabilidad barata que hay que correr primero.

**RC1 — Umbral de anclaje.** Si sobre una muestra anotada y calibrada de enlace
prensa↔registro (n≈500) resulta que **menos de ~35-40% de los 3.742 documentos
enlaza con algún referente registral**, o que el *recall* del enlace queda por
**debajo de ~50%**, entonces el ancla es demasiado delgada para identificar el
modelo de observación: la "identificación prestada" pasa de ser un modo de fallo
a ser el modo de operación normal, y F6 degenera en un HMM con priors elegantes.
En ese escenario cambio a **F4 con la disciplina de verificación de F5**, y la
tesis declara explícitamente que el objeto reconstruido es **el proceso tal como
fue narrado**, no el proceso — lo cual es un objeto legítimo y una tesis
honesta, solo menos ambiciosa.

**RC2 — Poder discriminativo sobre los casos reservados.** Si en los 5 casos
reservados el diagnóstico descompuesto de silencio **no logra distinguir Ventanas
o Bocamina** (procesos continuamente activos con cobertura intermitente y
picos episódicos) **de un proyecto genuinamente dormido**, entonces el modelo de
observación no tiene poder discriminativo y no justifica su coste: las 200-300
horas de ingesta registral compraron intervalos de credibilidad decorativos. Ahí
también me repliego a F4+F5.

Advertencia de método sobre esos casos: los 5 reservados **no pueden** usarse
para construir heurísticas del registro de referentes ni para ajustar el
enlazador. Si se usan para eso, RC2 deja de ser una refutación posible y el
diseño se vuelve infalsable — que es exactamente el vicio del que este proyecto
está tratando de salir.

**Un tercer criterio, no de refutación sino de honestidad**: si el track de
referentes emergentes (los conflictos sin objeto administrativo) termina con
identidad tan débil que no soporta análisis, hay que **reportarlo como hallazgo
sustantivo** — "una fracción X de los conflictos socioambientales de la
transición energética chilena no tiene existencia administrativa registrable" —
y no esconderlo como limitación técnica en un apéndice. Ese es el resultado que
un sociólogo debería querer encontrar.

# Adenda de correcciones al informe de tercera generación

**Fecha:** 2026-07-25. Motivo: (a) descriptivos completos del corpus, que refutan dos
afirmaciones propias; (b) auditoría externa (GPT) del informe del 2026-07-24, cuyas diez
objeciones se examinan una por una.

**Regla que sigo:** se registran las correcciones en lugar de editar en silencio, igual que
hizo el informe de cierre en su §11. Nada de lo retirado se conserva en el cuerpo principal.

---

## Parte A — Errores propios detectados por los descriptivos

### A1. RETIRADA: «pérdida irreversible de codificación UTF-8 (U+FFFD)»

**Lo que afirmé** (§1.4 del informe y memoria): que `contenido_completo` y las columnas `llm_*`
contenían U+FFFD, es decir pérdida irreversible de caracteres acentuados.

**[CD] Es falso.** El recuento de U+FFFD por columna es **0 en las ocho columnas examinadas**
(`contenido_completo`, `titulo`, `llm_summary`, `llm_project_name`,
`llm_contentious_action_type`, `llm_main_conflict_place_name`, `llm_demandant_actor_name`,
`llm_demanded_actor_name`).

**Causa del error:** los `?` que observé provenían del **terminal**, que renderiza en cp1252 la
salida del script. Inferí una propiedad del dato a partir de un artefacto de presentación. Es
exactamente el tipo de error que este comité está juzgando en otros, y me corresponde
registrarlo con el mismo estándar.

**Lo que sí hay [CD]:** doble codificación reparable (`Ã`) en 349 documentos de
`contenido_completo` (9,3 %) y en 4–15 valores de cada columna `llm_*`. Es un
`.encode('latin-1').decode('utf-8')` de distancia. **[REC]** Repararlo antes de cualquier
normalización de cadenas, y verificar que no introduce dobles reparaciones.

### A2. RETIRADA: «2.171 registros con `content_hash` repetido»

**[CD]** `content_hash` tiene 1.570 valores no nulos y **1.570 únicos: cero duplicados
reales**. El conteo anterior sumaba los 2.172 nulos como un valor repetido. `Hash_Contenido`
(otra columna, 466 no nulos) tiene 2 duplicados. La duplicación real del corpus se mide por
título normalizado: **66 duplicados**, cifra que se mantiene.

### A3. CORREGIDA Y AGRAVADA: la cobertura del 100 % de `llm_contentious_action_type`

**Lo que afirmé:** que el 100 % de cobertura sugería que no se permitió el nulo, y que por
tanto el conteo de eventos estaría inflado por construcción.

**[CD] El diagnóstico era incorrecto en su mecanismo y la situación es peor de lo que
describí, por dos razones distintas.**

**(i) Es un artefacto de selección, no de forzamiento.** `llm_include` y
`llm_contentious_action_present` son **constantes**: valen `True` en las 3.742 filas. El
archivo es el resultado de un filtro previo que eliminó los negativos. La consecuencia
práctica es que **la tasa de falsos positivos del extractor no es estimable desde este
archivo**: los documentos que el LLM juzgó sin acción contenciosa no están aquí. **[REC]** La
auditoría de la Fase 0 debe hacerse sobre la base candidata
(`07_auditoria_y_base_candidata_qwen_2026_06_22.xlsx`, 3.909 documentos) o sobre el corpus
previo al filtro, nunca sobre este CSV.

**(ii) No es una taxonomía: es texto libre y además multivaluado.**

| Campo | Valores distintos | Con frecuencia 1 |
|---|---:|---:|
| `llm_contentious_action_type` | **1.832** | 1.539 |
| `llm_conflict_type` | **2.588** | — |
| `llm_demandant_actor_type` | **1.047** | — |
| `llm_demanded_actor_type` | **814** | — |

La categoría modal (`recurso judicial`) cubre el 4,6 % del corpus. Hay valores de hasta 14
palabras. Y **muchos contienen varias acciones en una sola celda**: «protesta, huelga de
hambre, corte de ruta»; «reclamacion judicial, oposicion comunitaria, denuncia ambiental».

**[INF] Dos consecuencias.** Primera, contra el diseño previo: HEBRA v3 mapea estos 1.832
strings a siete `PROCEDURE_FAMILIES` mediante palabras clave, y el diseño lo presentaba como
«familia genérica cerrada»; en realidad es una reducción de 1.832 a 7 cuya tasa de error nunca
se midió. Un campo con 1.047 «tipos» de actor no es un campo de tipo.

**Segunda, y es un hallazgo a favor de la arquitectura propuesta:** que el propio extractor
haya tenido que escribir tres acciones en una celda es **evidencia directa, tomada del corpus,
de que la relación documento→acto es de muchos a muchos**. Hasta ahora ese era un argumento
teórico del agente de ontología. Ya no lo es: el dato lo registra, y el esquema de una fila por
documento no puede representarlo.

### A4. NUEVO: el crecimiento del corpus es compositivo, no de intensidad

**[CD]** Medios distintos activos por año frente a documentos por medio:

| Año | docs | medios distintos | docs/medio |
|---:|---:|---:|---:|
| 2011 | 22 | 12 | 1,83 |
| 2015 | 52 | 21 | 2,48 |
| 2018 | 117 | 44 | 2,66 |
| 2021 | 137 | 69 | 1,99 |
| 2024 | 434 | 111 | 3,91 |
| 2025 | 693 | **192** | 3,61 |

**[CD]** Los medios distintos se multiplican por **16** (12→192) mientras los documentos por
medio se multiplican por **2** (1,83→3,61), y esta última cifra está casi plana entre 2011 y
2021. El crecimiento del corpus proviene sobre todo de **medios que antes no aparecían**.

### A5. NUEVO Y CONTRA MI PROPIA HIPÓTESIS: no hay evidencia de *link rot*

**[CD]** Calidad del texto recuperado por tramo:

| Tramo | n | mediana de caracteres | % texto corto (<500) | % sin dominio |
|---|---:|---:|---:|---:|
| 2000-2011 | 69 | 3.534 | 4,3 | 39,1 |
| 2012-2015 | 225 | 3.208 | 3,1 | 49,3 |
| 2016-2018 | 343 | 3.471 | 2,0 | 33,2 |
| 2019-2021 | 654 | 4.215 | 2,9 | 36,2 |
| 2022-2024 | 1.405 | 3.844 | 2,0 | 26,7 |
| 2025-2026 | 1.029 | 3.705 | 1,7 | 22,0 |

**[INF]** La mediana de caracteres es esencialmente plana en veinticinco años. Los documentos
antiguos que sobreviven **no son de peor calidad** que los recientes. Eso es lo contrario de lo
que predice el decaimiento de enlaces, que es el mecanismo que yo había propuesto como
explicación más plausible del sesgo de recencia. Solo el % sin dominio registrado desciende
(39→22), señal débil y de metadato, no de contenido.

**[REC]** Mi hipótesis de sesgo de recencia por *link rot* queda sin apoyo empírico y se
degrada a una entre varias. Ver §B4, donde converge con la objeción del auditor externo.

### A6. NUEVO: el respaldo territorial es la mitad de lo que parecía

**[CD]** `llm_main_conflict_place_name` cubre 98,5 %, pero las columnas geográficas
normalizadas cubren mucho menos: `geo_region` **57,3 %**, `geo_provincia` **54,3 %**,
`geo_comuna` **52,8 %**. Y `geo_method` está vacío en 3.717 de 3.742 registros: solo 25
documentos declaran cómo se resolvió la geolocalización.

**[INF]** El *fallback* territorial de HEBRA v3 (`geo_comuna` → `geo_provincia` → `geo_region`)
opera sobre poco más de la mitad del corpus, no sobre el 98,5 % que sugiere el campo de lugar
sin normalizar. La corrección que propuse en el desacuerdo D4 —usar el territorio como ancla
primaria cuando el tipo de lugar indica que el objeto en disputa es el territorio— sigue en
pie, pero su cobertura efectiva es menor de lo que supuse.

### A7. NUEVO: `llm_confidence` no discrimina

**[CD]** Seis valores (0,80 · 0,85 · 0,90 · 0,95 · 0,98 · 1,00), mínimo 0,80, mediana 0,90.
Ningún documento del corpus tiene confianza declarada por debajo de 0,80.

**[INF]** No sirve como filtro ni como covariable de calidad. Cualquier ponderación por
confianza de la extracción es, en la práctica, una constante. (`llm_requires_manual_review`
marca 235 documentos y sí es utilizable.)

### A8. NUEVO: cifras que refuerzan lo ya dicho

- **El Estado como demandado en el 31,7 % de los documentos.** Confirma con dato el riesgo que
  el agente de ontología calificó como *«el sesgo más peligroso, porque no produce ruido,
  produce estructura falsa»*: una díada contenciosa con el Estado como nodo genera un hub y
  componentes gigantes.
- **La ausencia de proyecto está estructurada con tamaño de efecto moderado**, no solo
  visualmente: χ²(15) = 244,3, p = 1,9·10⁻⁴³, **V de Cramér = 0,260** para tipo de lugar;
  χ²(18) = 81,9, p = 3,9·10⁻¹⁰, **V = 0,284** para acción contenciosa.
- **La curva de claves curadas, completa** (corrige la cifra parcial que reporté):

| Claves curadas | Docs cubiertos | % del corpus completo |
|---:|---:|---:|
| 100 | 1.335 | 35,7 |
| 400 | 1.972 | 52,7 |
| **600** | 2.172 | **58,0** |
| 1.000 | 2.572 | 68,7 |
| 1.409 (todas) | 2.981 | **79,7** |

  Con el presupuesto de ~600 claves que el arquitecto A había fijado como límite, se cubre el
  **58 % del corpus**, no el 90 %. La conclusión de §5.4 se mantiene y queda mejor cuantificada.
- **Concentración regional:** de los documentos georreferenciados, Antofagasta 16,2 % y
  Valparaíso 12,3 % — un tercio del corpus georreferenciado en dos regiones (litio y
  Quintero-Puchuncaví).
- **Cobertura del nombre de proyecto por tramo:** 76,8 % (2000-2011), 89,8 % (2012-2015),
  80,5 %, 77,8 %, 79,6 %, 78,7 %. **Plana.** Se confirma que lo que determina la ausencia es el
  tipo de conflicto, no la época.

---

## Parte B — Respuesta a la auditoría externa

Diez objeciones. **Acepto ocho sin reservas, acepto una con una reparación del argumento, y en
una el auditor tiene razón y mis propios descriptivos nuevos la refuerzan contra mí.**

### B1. ACEPTADA — ARI y NMI no están «indefinidos»

El auditor tiene razón y la formulación era técnicamente incorrecta. ARI y NMI **están
perfectamente definidos** sobre las particiones planas que HEBRA y FTD produjeron, y los
cálculos previos no son inválidos.

**Formulación corregida, que reemplaza a la del informe:** ARI y NMI midieron correctamente el
acuerdo entre las particiones que ambos sistemas produjeron. Lo que no tienen es **validez de
constructo** respecto del objeto teórico que ahora se propone: no hay una extensión estándar de
ARI a recubrimientos blandos con solapamiento y anidamiento, de modo que esas métricas son
descriptivamente válidas para las salidas y **insuficientes para validar el objeto multicapa**.

### B2. ACEPTADA EN LA FORMA, CON REPARACIÓN — el argumento presuponía dos particiones

Objeción correcta y es la más aguda de las diez. El argumento del fiscal supone que la
identidad contenciosa es una **relación de equivalencia**, y la transitividad es justamente lo
dudoso: A y B comparten actores y bien en disputa; B y C comparten territorio y repertorio; A y
C no son el mismo conflicto.

**Reparación del argumento como dilema.** La conclusión no depende del supuesto, porque ambas
ramas llevan al mismo sitio:

> Sea `R_c` la identidad contenciosa.
> **Rama 1** — Si `R_c` es una relación de equivalencia y no refina ni es refinada por la
> identidad institucional `R_i`, entonces ninguna partición única ni ningún árbol de
> particiones anidadas representa a ambas.
> **Rama 2** — Si `R_c` no es transitiva, entonces `R_c` **no induce una partición en absoluto**,
> y una partición es todavía menos adecuada que en la rama 1.
> En ambos casos: **una partición de documentos es insuficiente.**

El auditor lo señala él mismo («eso incluso fortalecería la necesidad de abandonar
particiones»). **[REC]** La versión publicable es el dilema, no la demostración por dos
particiones; y determinar en cuál de las dos ramas estamos es una **pregunta empírica
interesante por sí misma** —¿es la identidad contenciosa transitiva?— que ninguna literatura
ha planteado.

### B3. ACEPTADA — «ambos adjudicadores tenían razón» es demasiado fuerte

Correcto. Afirmarlo exigiría haber establecido antes que el instrumento preguntaba por ambas
relaciones, que cada uno aplicó correctamente una relación definida, y que había evidencia
suficiente en los documentos. Nada de eso está establecido.

**Formulación corregida:** *la divergencia no puede resolverse sin especificar primero la
relación de identidad; los juicios de ambos adjudicadores son compatibles con relaciones
distintas y, por ello, no son directamente comparables.* Esto es más débil que lo que escribí y
sigue bastando para retirar P1 de la lista de preguntas empíricas.

### B4. ACEPTADA, Y MIS PROPIOS DATOS NUEVOS LA REFUERZAN

El auditor sostiene que del corpus solo no puede identificarse cuánto del crecimiento es
recuperación y cuánto es incidencia o saliencia real, y que en algunos pasajes yo concluía de
hecho que la explicación es el índice.

**Tiene razón, y §A5 lo agrava contra mí:** el mecanismo concreto que yo había propuesto como
más plausible —decaimiento de enlaces— **no tiene apoyo en los datos**, porque la mediana de
caracteres de los documentos antiguos es indistinguible de la de los recientes. Y §A4 muestra
que el crecimiento es sobre todo **compositivo** (×16 en medios distintos frente a ×2 en
documentos por medio), lo que es compatible tanto con proliferación real de medios digitales
chilenos como con mayor disponibilidad de medios pequeños en el índice. **El corpus no
discrimina entre ambas.**

**Formulación corregida, que reemplaza a la de §1.1:** *el corpus no permite separar cambios en
la incidencia o saliencia del conflicto de cambios en la probabilidad de recuperación
documental.* La consecuencia metodológica **no cambia y es lo importante**: latencia, silencio,
intensidad y reactivación no son identificables sobre este corpus sin un segundo marco de
observación.

**Acepto además la objeción adicional, que es la más útil de las diez:** un modelo de cobertura
**no puede estimarse con el propio corpus sesgado**. Necesita un denominador externo —archivos
históricos de medios, Nexis/Factiva, conteos anuales de publicación por medio, GDELT, o
muestras retrospectivas manuales—. La tarea «estimar el modelo de cobertura» de la Fase 0
estaba mal especificada y se reescribe: **conseguir un denominador externo, o declarar el
estimando como contención mediáticamente visible y no estimar cobertura en absoluto.**

### B5. ACEPTADA — F2 no fue refutada como familia

Correcto, y la distinción importa porque mi propia arquitectura depende de referentes
declarados.

**Formulación corregida:** queda refutada **una columna vertebral basada exclusivamente en
claves curadas de proyecto** (600 claves cubren el 58 % del corpus; el techo absoluto es
79,7 %). **No** queda refutada la identidad declarada por claves referenciales **de tipos
múltiples** —proyecto, expediente, territorio, cuenca, instalación, instrumento, díada
contenciosa, organización—, que es precisamente lo que un log centrado en objetos propone y de
lo que L1 y L3 dependen.

### B6. ACEPTADA — OCEL es infraestructura, no ontología

Correcto. Escribí que L1 es «la realización computable» del formalismo `H = (V,P,⊑,T,μ)`, y eso
concede demasiado. OCEL aporta eventos, objetos tipados, relaciones evento-objeto y
objeto-objeto, calificadores y atributos variables en el tiempo. **No aporta** pertenencia
graduada `μ`, recubrimientos blandos, subsunción, relaciones procesuales tipadas ni manejo de
incertidumbre sobre la correferencia. Todo eso es **extensión que hay que diseñar y validar
encima**, y presentarlo como resuelto sería exactamente el tipo de sobreafirmación que este
comité está juzgando.

**Formulación corregida:** OCEL es una infraestructura representacional adecuada para almacenar
eventos vinculados a múltiples objetos tipados; la ontología sociológica, las pertenencias
graduadas y las vistas de proceso deben diseñarse y validarse sobre ella.

### B7. ACEPTADA — el criterio κ ≥ 0,60 para L0 estaba mal planteado

Es el error técnico más claro que señala el auditor. La correferencia es una tarea de
**agrupamiento de menciones**, no de clasificación con categorías fijas compartidas; el κ de
Cohen no es la métrica apropiada.

**Criterio de refutación de L0, reescrito y descompuesto:**

| Componente | Métrica | Umbral de go/no-go |
|---|---|---|
| Detección de menciones de acto | precisión / recall / F1 | F1 ≥ 0,75 |
| Atributos del acto (tipo, actores) | κ de Cohen o α de Krippendorff | α ≥ 0,67 |
| Correferencia entre menciones | B³, CEAF, LEA, **CoNLL F1** | CoNLL F1 ≥ 0,65 |
| Fecha del acto | exactitud con tolerancia (±3, ±7, ±30 días) | ≥ 0,80 a ±7 días |
| Retrospectividad | F1 o κ | F1 ≥ 0,70 |

Ningún umbral único decide la viabilidad de la arquitectura; cada capa tiene su puerta.

### B8. ACEPTADA — *date-selection F1* no sustituye la evaluación de delimitación

Correcto, y mi redacción sugería sustitución al presentarla como abaratamiento. *Date-selection
F1* responde «¿recuperó las fechas importantes?» y no responde si delimitó bien el proceso, si
mezcló dos conflictos, si fragmentó uno, ni si atribuyó los actos a los actores correctos.

**Adopto el benchmark de tres niveles del auditor:**

| Nivel | Evalúa | Métrica |
|---|---|---|
| **Acto** | ¿extrajo y correferenció bien los actos? | B³ / CoNLL F1 + F1 de menciones |
| **Proceso** | ¿asignó cada acto a las vistas institucional y contenciosa correctas? | métricas de recubrimiento; fragmentación y mezcla reportadas por separado |
| **Timeline** | ¿recuperó los hitos y su orden? | date-selection F1 |

### B9. ACEPTADA — el dataset de Miranda no valida L0

Correcto. Es agrupamiento de documentos por historia: el átomo sigue siendo el documento, la
etiqueta es la historia, no identifica actos internos, no modela relaciones muchos a muchos, no
cubre procesos de años y no valida identidad contenciosa. Escribí «calibración externa de la
capa L0/L1» y eso es más de lo que el recurso permite.

**Uso corregido:** validar un *baseline* de agrupamiento de noticias por historia en español y
comprobar transferencia lingüística. Nada más. Sigue siendo valioso porque es el único recurso
con etiqueta humana en español que apareció, pero no es gold de la capa documento→acto.

### B10. ACEPTADA — las afirmaciones de vacío absoluto se rebajan

Correcto, y mis propios agentes ya habían marcado estos puntos como «no encontrado, no
inexistente»; el resumen que entregué endureció lo que el informe decía con cuidado. Se
rebajan a:

> La revisión realizada no encontró benchmarks consolidados que evalúen explícitamente la
> delimitación de procesos socioambientales prolongados, ni aplicaciones identificadas de OCEL
> a política contenciosa.

El auditor añade un dato que **debilita parcialmente la novedad y hay que incorporarlo**: ya
existe trabajo emergente de extracción de logs centrados en objetos **desde texto**, aunque no
en conflictos socioambientales. La contribución, entonces, no es «conectar texto con OCEL» sino
«aplicarlo a política contenciosa con un modelo de observación explícito», que es un reclamo
más estrecho y más defendible.

---

## Parte C — Consecuencias sobre el plan

**[REC] Acepto la propuesta del auditor de sustituir el desarrollo de OCMO por una puerta
go/no-go barata**, y la considero mejor que mi Fase 0 porque produce un dato antes que un
documento. Con dos precisiones que salen de la Parte A:

1. **La auditoría de acción contenciosa no puede hacerse sobre este CSV** (§A3-i): los
   negativos fueron eliminados por el filtro. Debe hacerse sobre la base candidata de 3.909 o
   sobre el corpus previo.
2. **Añadir al piloto la normalización de `llm_contentious_action_type`** (§A3-ii): 1.832
   strings libres y multivaluados es un problema anterior a la correferencia, y HEBRA v3 lo
   estaba reduciendo a siete familias sin medir el error de esa reducción.

**Puerta go/no-go, en orden de ejecución:**

1. Auditar 200 documentos de la **base candidata** para estimar la tasa de falsos positivos de
   «acción contenciosa presente».
2. Anotar manualmente 100–150 documentos con: menciones de acto, fecha del acto,
   retrospectividad, actores, objeto institucional y objeto territorial.
3. Medir extracción y correferencia con las métricas de §B7, no con un κ único.
4. Construir un OCEL piloto **solo para Dominga y Bocamina**.
5. Comprobar si las vistas institucional y contenciosa pueden producirse **sin decisiones ad
   hoc** — y aprovechar el piloto para responder la pregunta de §B2: ¿es transitiva la
   identidad contenciosa?
6. Recién entonces decidir si OCMO se convierte en la arquitectura central.

**[DT] Jerarquía de afirmaciones, adoptada del auditor**, porque ordena bien lo que este comité
puede y no puede sostener hoy:

| Estatus | Afirmación |
|---|---|
| **Razonablemente establecido** | Una única partición documental es insuficiente para representar a la vez las identidades institucional y contenciosa |
| **Hipótesis representacional fuerte** | Un log centrado en objetos con múltiples vistas las representa mejor |
| **Hipótesis empírica no probada** | Los actos, objetos y relaciones necesarios pueden extraerse con fiabilidad suficiente de este corpus |
| **Hipótesis causal más exigente** | Un modelo mediático más anclas institucionales permite inferir estados latentes del conflicto |

Solo la primera está cerca de estar demostrada, y las otras tres deben probarse en ese orden.

# CODEBOOK DE ACTOS CONTENCIOSOS — v1.2

**Estado:** versión definitiva previa a la anotación. Los sellos de `37b68be` (v1) y `0c21342`
(v1.1) quedan superados; este es el sello vigente. **`v2` sigue reservado** para la versión posterior
a la reunión de reconciliación. **No anotar hasta que este archivo esté sellado en
`FREEZE_MANIFEST_MINIPILOTO.txt`.**

**Qué se está midiendo.** Si dos personas, leyendo las mismas noticias con estas reglas,
identifican los mismos actos, les asignan el mismo estatus temporal, los mismos actores y
objetos, y agrupan igual las menciones que hablan del mismo acto. **No** se está midiendo un
sistema automático, ni evaluando ninguna arquitectura.

---

## 0. Los tres niveles, y por qué no deben confundirse

| Nivel | Qué es | Quién lo produce |
|---|---|---|
| **Documento** | Una noticia. Es la **unidad de observación** | Dado |
| **Mención de acto** | Un tramo de texto de un documento que refiere a **un** acto | **Lo anota usted** |
| **Acto** | Clase de menciones que refieren al mismo acto del mundo | Se construye **después**, agrupando menciones |

**Regla fundacional.** Un documento puede contener **cero, una o muchas** menciones de acto.
No suponga que cada noticia trae un acto, ni que trae solo uno. En este corpus, más de un
tercio de los documentos registra más de una acción en su metadato, así que esperar varias
menciones por documento es lo normal, no la excepción.

**Regla de evidencia.** Toda mención exige un **span textual literal** que la sostenga. Sin
cita no hay mención. Si usted "sabe" que ocurrió algo pero el texto no lo dice, no se anota.

**Regla de localización.** Además de copiar el span, debe anotar **dónde está**:
`span_inicio` y `span_fin` son posiciones de carácter sobre `texto_completo`, con **inicio
inclusivo y fin exclusivo**, de modo que se cumpla exactamente

```
texto_completo[span_inicio:span_fin] == span_textual
```

Sin esos dos números, la métrica de acuerdo en detección **no es calculable**: dos anotadores
que copian frases distintas del mismo pasaje no pueden emparejarse por comparación de cadenas,
y menos aún cuando la misma frase aparece varias veces en el documento. Cómo obtenerlos, en
`INSTRUCCIONES_ANOTADORES.md` §4.b.

---

## 1. Qué cuenta como acto contencioso

**Definición.** Una intervención singular, atribuible a un agente identificable, situada en el
tiempo, dirigida a otro y orientada a alterar —o a impedir que se altere— el estado de una
disputa socioambiental.

### Incluye
- Actos con agente nombrable, aunque sea colectivo o institucional («la comunidad», «el SEA»).
- Actos que fracasan o son rechazados: un recurso desestimado **es** un acto.
- Actos de cualquiera de las partes: empresa, comunidad, Estado, tribunal, sindicato, ONG.

### Excluye
- Hechos sin agente: un derrame accidental, una marea roja, una sequía. Son **eventos del
  mundo**, no actos contenciosos. (Sí es acto la *denuncia* del derrame.)
- Descripciones de estado: «la planta sigue cerrada», «la bahía está contaminada».
- Análisis, opinión, contexto, pronóstico.
- Actos ajenos a la disputa socioambiental: un cambio de gerencia sin relación con el conflicto.

### Casos fronterizos, resueltos
| Caso | Decisión | Por qué |
|---|---|---|
| «La empresa informó que redujo sus emisiones un 30 %» | **No es acto** salvo que la reducción sea una obligación en disputa | Es un dato, no una intervención en la disputa |
| «El seremi visitó la planta» | **Acto** si la visita es fiscalización; **no** si es protocolar | La prueba es si altera el estado de la disputa |
| Un derrame + la denuncia del derrame | **Una** mención (la denuncia). El derrame se anota como `estado_o_consecuencia` si el texto lo trata como resultado | El derrame no tiene agente contencioso |
| «Vecinos llevan 20 años reclamando» | **No es mención de acto**: no individúa un acto | Es una caracterización agregada, no un acto datable |

**Regla de abstención.** Si no puede decidir si un tramo es acto, márquelo como mención con
`clase_de_acto = INDECIDIBLE` y `confianza = baja`, y escriba por qué en `nota`. **Abstenerse
es una respuesta válida y esperada.** No fuerce una clasificación.

---

## 2. `estatus_realizativo` — el eje temporal

**Es el eje que más desacuerdo puede producir. Léalo entero.**

| Valor | Definición | Prueba operacional |
|---|---|---|
| `realizado` | El acto ocurrió y el texto lo reporta como ocurrido, dentro del ciclo noticioso de la publicación | Verbo en pasado o presente perfectivo **y** el acto es la noticia |
| `anunciado` | Se declara la intención de ejecutarlo. Aún no ocurre | «anunció que presentará», «advirtió que recurrirá» |
| `retrospectivo` | Ocurrió **antes del episodio temporal principal que el documento narra**, y el texto lo presenta como antecedente de ese episodio, no como la noticia | Ver §2.2: es una relación **narrativa**, no una distancia en días |
| `proyectado_por_tercero` | Alguien distinto del ejecutante afirma que ocurrirá o debería ocurrir | «el alcalde pidió que se fiscalice», «expertos esperan que el tribunal falle» |
| `estado_o_consecuencia` | No es un acto sino un estado resultante | «la planta permanece cerrada», «el proyecto sigue paralizado» |
| `discurso_sin_acto` | Opinión, análisis o valoración sin acción imputable | Columna, editorial, «a juicio del académico…» |

### Las seis distinciones difíciles

**(a) `realizado` frente a `anunciado`.**
La prueba es **si el acto ya produjo efectos**, no el tiempo verbal.
- «La comunidad **presentó** un recurso» → `realizado`.
- «La comunidad **anunció** que presentará un recurso» → `anunciado`. Son **dos actos posibles**
  y solo uno ocurrió: el anuncio. Anote **una** mención `anunciado` cuyo contenido es el recurso.
- «La comunidad anunció ayer un recurso que **ingresó** esta mañana» → **dos menciones**: el
  anuncio (`realizado`, clase `accion_discursiva_formal`) y el ingreso (`realizado`, clase
  `accion_judicial`).
- **Regla dura:** `anunciado` **nunca** se convierte en acto realizado por inferencia. Si el
  texto no dice que ocurrió, no ocurrió. Un anuncio es una **mención estructurada** con vida
  propia: se registra, se describe y queda disponible para vincularse después con su ejecución
  o su abandono (§2.1).

**(b) Acto frente a consecuencia.**
- «El tribunal **anuló** la RCA» → acto `realizado`.
- «Tras el fallo, **el proyecto quedó sin permiso**» → `estado_o_consecuencia`.
- Ambos pueden estar en la misma oración y son **dos menciones distintas**.

**(c) Acto frente a declaración.**
Una declaración **es** un acto si es un acto de habla formal dirigido a la disputa
(`accion_discursiva_formal`): declaración pública de una organización, carta abierta,
pronunciamiento del municipio.
**No** es acto si es una opinión personal citada por el medio: «"esto es inaceptable", dijo el
vecino» → `discurso_sin_acto`.
**La prueba:** ¿la emite una parte, en su calidad de parte, con destinatario? Entonces es acto.

**(d) Decisión institucional frente a trámite.**
- `decision_institucional`: resuelve algo. Aprobación, rechazo, fallo, sanción, decreto.
- `procedimiento_administrativo`: hace avanzar un expediente sin resolverlo. Ingreso a
  evaluación, adenda, prórroga, requerimiento de información, admisibilidad.
- **Caso fronterizo:** declarar admisible un recurso **es trámite**; acogerlo **es decisión**.
- **Caso fronterizo:** una medida cautelar **es decisión**, aunque sea provisional: cambia el
  estado jurídico.

**(e) Acción colectiva frente a cobertura de una acción pasada.**
- «Cientos marcharon **ayer**» → `realizado`.
- «La marcha **de 2019** fue el punto de quiebre» → `retrospectivo`.
- «El movimiento **ha realizado** decenas de marchas» → **no es mención**: no individúa un acto.

**(f) Fecha del acto frente a fecha de publicación.**
Son cosas distintas y **debe anotar la del acto**. Si el texto no la da, use la regla de §5.
El error más frecuente y más grave de esta anotación es copiar la fecha de publicación.

---

## 2.1 El anuncio como mención estructurada

Un acto `anunciado` **no genera nodo de acto realizado**, ni en el piloto ni después. Pero
tampoco es un residuo: es una **promesa pública fechada**, y saber cuáles se cumplen y cuáles no
es información sobre el proceso que ningún sistema previo del proyecto usó.

Por eso el anuncio se anota con dos campos adicionales:

| Campo | Valores | Cuándo |
|---|---|---|
| `estado_ejecucion` | `ejecutado` · `abandonado` · `desconocido` | Solo para menciones `anunciado`. Es lo que **este documento** permite saber, no lo que usted sepa por otra vía |
| `vinculo_ejecucion` | `mencion_id` o vacío | Si en **este mismo paquete** hay una mención del acto efectivamente ejecutado, anótela aquí |

**Reglas:**
- `estado_ejecucion = desconocido` es el valor **por defecto y esperado**. La mayoría de los
  anuncios no tendrán seguimiento en una muestra de 30 documentos.
- `abandonado` solo si el texto lo dice («finalmente no presentaron el recurso»). No lo infiera
  del silencio.
- El vínculo anuncio→ejecución **no es correferencia**: son dos actos distintos. Va en
  `vinculo_ejecucion`, nunca en `correferencia_con`.
- Dos anuncios del mismo acto futuro, en documentos distintos, **sí** son correferentes entre
  sí: es el mismo acto de anunciar.

---

## 2.2 `retrospectivo` se define por la relación narrativa, no por los días

**Regla.** Identifique primero **el episodio temporal principal que el documento narra**: aquello
que el documento presenta como su noticia. Un acto es `retrospectivo` si el documento lo sitúa
**antes** de ese episodio y lo usa como antecedente, contexto o causa.

**No es una frontera de calendario.** Un acto ocurrido hace tres días puede ser `retrospectivo`
si el documento narra otra cosa y lo invoca como antecedente; un acto de hace ocho meses puede
ser `realizado` si **es** la noticia (por ejemplo, un fallo que recién se hace público).

**Prueba operacional.** Pregúntese: *¿este acto es lo que el documento viene a contar, o es
aquello que el documento necesita contar para que se entienda lo que viene a contar?* Lo
segundo es `retrospectivo`.

| Frase | Estatus | Por qué |
|---|---|---|
| «El tribunal anuló ayer la RCA» (titular del documento) | `realizado` | Es el episodio principal |
| «El tribunal anuló ayer la RCA. **El proyecto había sido aprobado en 2021** tras…» | el segundo es `retrospectivo` | Antecedente del episodio principal |
| «A ocho meses del fallo, **la Corte Suprema recién notificó** su sentencia» | `realizado` | La notificación es la noticia, pese a la distancia |
| «La comunidad recordó **la marcha de 2019**» | `retrospectivo` | Antecedente invocado |

**Los 60 días son solo una bandera analítica.** El campo `dias_acto_publicacion` se **calcula
después**, no se anota, restando `fecha_acto` de `fecha_publicacion`. Sirve para describir la
distribución y para detectar casos donde la etiqueta narrativa y la distancia temporal
divergen —que son precisamente los casos interesantes—, **no** para decidir la etiqueta.

**Si no puede fechar el acto** pero el texto lo presenta claramente como antecedente del
episodio principal, marque `retrospectivo` y `precision_temporal = desconocida`. La etiqueta no
depende de tener la fecha.

**Si el documento no tiene un episodio principal identificable** —una crónica de repaso, un
balance anual— márquelo en `nota` y trate todos sus actos como `retrospectivo`, salvo los que el
texto sitúe explícitamente en el presente de la publicación.

---

## 3. `clase_de_acto` — lista cerrada de nueve valores

| Valor | Incluye | Contraejemplo |
|---|---|---|
| `decision_institucional` | RCA aprobada/rechazada, fallo, sentencia, sanción, multa, decreto, ley promulgada, revocación | Un informe técnico sin efecto resolutivo |
| `procedimiento_administrativo` | Ingreso a evaluación, adenda, prórroga, requerimiento, fiscalización, formulación de cargos, admisibilidad | El fallo que cierra ese procedimiento (es decisión) |
| `accion_judicial` | Recurso de protección, demanda, reclamación judicial, querella, medida cautelar solicitada | La resolución del tribunal (es decisión) |
| `accion_colectiva` | Protesta, marcha, toma, corte de ruta, huelga, bloqueo, funa | Una declaración firmada (es discursiva) |
| `accion_discursiva_formal` | Declaración pública de una organización, carta abierta, denuncia formal ante autoridad, pronunciamiento municipal | Una cita de opinión personal |
| `acto_de_mercado_o_corporativo` | Venta de activos, cambio de titular, retiro del proyecto, anuncio de inversión, cierre voluntario | Un resultado financiero |
| `instancia_participativa` | Consulta indígena, PAC, mesa de diálogo, cabildo | Una reunión privada sin marco formal |
| `INDECIDIBLE` | Solo cuando la abstención de §1 aplica: hay un tramo que **podría** ser acto pero usted no puede decidirlo | Un tramo que claramente no es acto — ese no se anota |
| `SIN_ACTO` | **Valor reservado para la fila `-M00` de un documento sin ninguna mención de acto.** Nunca se usa en una fila con `span_textual` | Un documento con al menos una mención: entonces no hay fila `-M00` |

**Ejemplos trabajados de las clases que más se confunden:**

| Frase | Clase | Por qué |
|---|---|---|
| «El Tercer Tribunal Ambiental **acogió** la reclamación y anuló la RCA» | `decision_institucional` | Resuelve: cambia el estado jurídico |
| «El tribunal **declaró admisible** la reclamación» | `procedimiento_administrativo` | Hace avanzar el expediente sin resolverlo |
| «La comunidad **presentó** una reclamación ante el tribunal» | `accion_judicial` | Es la parte quien acciona |
| «Vecinos **cortaron** la ruta durante seis horas» | `accion_colectiva` | Acción de calle |
| «La junta de vecinos **emitió una declaración** exigiendo el cierre» | `accion_discursiva_formal` | Acto de habla de una parte, con destinatario |
| «"Es una vergüenza", **dijo** un pescador» | no se anota → `discurso_sin_acto` en `estatus` | Opinión personal citada por el medio |
| «Enel **anunció el retiro** del proyecto» | `acto_de_mercado_o_corporativo`, estatus `realizado` | El anuncio corporativo de retiro **es** el acto |
| «El SEA **abrió** el proceso de consulta indígena» | `instancia_participativa` | Apertura de la instancia |

**Si `INDECIDIBLE` supera el 10 % de sus menciones, deténgase y avísele a quien coordina.** Es
señal de que la tipología falla, no de que usted anota mal.

---

## 3.1 Cuándo separar un acto en varios — regla de cambio sustantivo

Aplica sobre todo a la acción colectiva, pero vale para cualquier clase.

**Regla.** Separe en actos distintos cuando cambie **sustantivamente** alguno de estos cinco:

| Dimensión | Ejemplo de cambio que separa |
|---|---|
| **Modalidad** | Una marcha y una huelga de hambre |
| **Objetivo inmediato** | Exigir el cierre de la planta y exigir la renuncia del seremi |
| **Lugar** | Frente a la municipalidad y en la entrada de la planta |
| **Actor ejecutor** | Convocada por el sindicato y convocada por la junta de vecinos |
| **Intervalo temporal** | Separadas por días, o por una interrupción que el texto marca |

Si ninguno cambia sustantivamente, es **un** acto. El día calendario **no** es criterio: una toma
que dura tres días es un acto; dos marchas el mismo día con objetivos distintos son dos.

### `ACTO_COMPUESTO` — marca provisional

Cuando una acción colectiva **integra varias modalidades** y el texto **no permite separarlas de
forma inequívoca** —«la jornada incluyó marcha, corte de ruta y funa frente a la empresa», sin
más detalle— anote **una sola mención** y marque la columna `acto_compuesto = si`, listando en
`modalidades` las que el texto nombra, separadas por `;`.

- `acto_compuesto` es una **columna aparte**, no un valor de `clase_de_acto`: el acto compuesto
  igual tiene su clase (`accion_colectiva` en la práctica totalidad de los casos).
- **No** infiera una separación que el texto no sostiene: forzarla es peor que marcar el
  compuesto.
- Es una marca **provisional**: su frecuencia es un resultado del piloto. Si supera el 15 % de
  las menciones de acción colectiva, la regla de cambio sustantivo no es aplicable con este
  material y hay que rediseñar la granularidad en `v2`.

---

## 4. Actores y objetos

| Campo | Qué anotar | Regla |
|---|---|---|
| `actor_ejecutor` | Quien ejecuta el acto, **tal como lo nombra el texto** | No normalice, no expanda siglas, no infiera |
| `actor_destinatario` | Contra quién o ante quién se dirige | Vacío si el texto no lo dice |
| `objeto_institucional` | Expediente, RCA, causa, contrato, permiso o instrumento **nombrado en el texto** | Vacío si no hay uno nombrado. **No lo deduzca del proyecto** |
| `objeto_territorial` | El sitio en disputa, al nivel más fino que el texto nombre | «bahía de Quintero» es más fino que «región de Valparaíso» |

**Regla del Estado.** Si el ejecutor es un órgano estatal, anote el **órgano específico** (SEA,
SMA, Comité de Ministros, Tercer Tribunal Ambiental), **nunca** «el Estado» o «el Gobierno»,
salvo que el texto solo diga eso. En el corpus, un actor demandado de tipo estatal aparece en
el 31,7 % de los documentos, y colapsarlos en «Estado» destruye la información.

**Regla de ambigüedad institucional.** Si el texto dice «la autoridad ambiental» sin precisar,
anote literalmente «la autoridad ambiental» y marque `confianza = media`. No adivine cuál es.

---

## 5. Fecha del acto y precisión

| `precision_temporal` | Cuándo | Qué anotar en `fecha_acto` |
|---|---|---|
| `dia` | El texto da día exacto, o dice «ayer» / «este martes» y la fecha de publicación permite derivarlo | AAAA-MM-DD |
| `mes` | Solo mes y año | AAAA-MM |
| `anio` | Solo año | AAAA |
| `desconocida` | No hay información temporal del acto | vacío |

**No use la fecha de publicación como fecha del acto.** Si el acto es la noticia del día y el
texto dice «hoy», entonces coinciden y eso es correcto — pero debe ser una decisión, no un
automatismo.

---

## 6. Correferencia de menciones

**Qué es y qué NO es.** Correferencia significa **una sola cosa**: que dos menciones se refieren
al **mismo acto del mundo**. No significa que traten del mismo conflicto, del mismo proyecto, ni
del mismo proceso.

> **Prohibido en este piloto:** usar `correferencia_con` para expresar que dos actos
> **distintos** pertenecen al mismo proceso contencioso. Son dos relaciones diferentes y aquí
> solo se anota la primera. La pertenencia procesual se trata aparte (§6.1).

Al terminar cada documento, revise si alguna de sus menciones refiere al mismo acto que otra,
del mismo o de **otro** documento del paquete.

**Criterio de identidad de acto:** mismo tipo de acción + mismo ejecutor + mismo destinatario u
objeto + fecha compatible. Los cuatro, no tres de cuatro.

- Registre en `correferencia_con` los `mencion_id` correferentes, separados por `;`.
- **Es simétrico:** si A refiere a B, anótelo en ambas filas.
- Ante la duda, **no** correfiera y marque `confianza = baja`.

### Seis casos operativos

**(a) Fecha compatible.** Compatible no es idéntica. Dos menciones son compatibles si sus fechas
no se contradicen dada su precisión: `2022-06-17` es compatible con `2022-06` y con `2022`; no
lo es con `2022-07-04`. Si una mención tiene `precision_temporal = desconocida`, la fecha **no
bloquea** la correferencia, pero tampoco la sostiene: decida por los otros tres criterios.

**(b) Nombres alternativos del mismo actor.** «Enel», «Enel Generación Chile», «la eléctrica
italiana» y «la empresa» pueden ser el mismo ejecutor. Correfiera si el texto permite
establecer la equivalencia **dentro del documento o del paquete**; no si usted la sabe por fuera.
Use el glosario congelado (`GLOSARIO_SIGLAS.md`) para las siglas institucionales. Deje la
justificación en `nota`.

**(c) Anuncio frente a ejecución.** **NO son correferentes.** Son dos actos distintos: el acto
de anunciar y el acto anunciado. El vínculo va en `vinculo_ejecucion` (§2.1), nunca en
`correferencia_con`. Dos **anuncios** del mismo acto futuro, en documentos distintos, **sí** son
correferentes entre sí.

**(d) Decisiones sucesivas del mismo expediente.** **NO son correferentes.** El rechazo del
Comité de Ministros y el fallo posterior del Tribunal Ambiental sobre el mismo proyecto son dos
actos, aunque compartan expediente. Pertenecen al mismo proceso, que es otra relación (§6.1).
La única excepción: dos menciones de **la misma resolución** —una que la anuncia y otra que la
detalla— sí correfieren.

**(e) Acciones repetidas por el mismo actor.** Dos protestas de la misma organización en fechas
distintas son **dos actos**. Aplique la regla de cambio sustantivo (§3.1): si cambia el
intervalo temporal, son distintos. Si el texto es ambiguo sobre si hubo una o varias
—«han protestado en reiteradas ocasiones»— no es mención de acto (§1, caso fronterizo).

**(f) Abstención por evidencia insuficiente.** Si el texto no permite establecer los cuatro
criterios, **no correfiera**. Deje `correferencia_con` vacío, marque `confianza = baja` y
explique en `nota` qué faltó. **La no-correferencia por abstención es un resultado válido y se
mide como tal**; forzarla contamina la métrica más que omitirla.

**Ejemplo positivo:** dos noticias de medios distintos, del 18 y 19 de junio de 2022, sobre el
mismo anuncio de cierre de la Fundición Ventanas → correferentes.
**Contraejemplo:** el cierre de la unidad I y el cierre de la unidad II de Bocamina → actos
distintos, mismo proceso, **no** correferentes.

### 6.1 Pertenencia a un mismo proceso contencioso — NO se anota aquí

Que dos actos distintos pertenezcan a un mismo proceso es una relación **de otro tipo y de otro
nivel**, y **no se anota en este piloto**. Se preguntará por separado, después de entregar la
hoja, sobre pares concretos y con una pregunta propia.

La razón es metodológica: si la pertenencia procesual se dedujera de cadenas de correferencia,
el resultado sería un artefacto del cierre transitivo y no un juicio. El proyecto ya cometió una
vez el error de derivar una conclusión de una construcción propia y tuvo que retirarla.

---

## 7. Confianza

| Valor | Cuándo |
|---|---|
| `alta` | El texto es explícito en acto, agente y tiempo |
| `media` | Falta un elemento pero la mención es clara |
| `baja` | Anotó bajo duda razonable; otro anotador competente podría discrepar |

Usar `baja` no es un defecto: permite separar el desacuerdo genuino del error.

---

## 8. Lo que este codebook NO resuelve, y se sabe

1. **La frontera entre `accion_discursiva_formal` y `discurso_sin_acto`** cuando una autoridad
   opina en calidad de autoridad. Es el punto donde espero más desacuerdo.
2. **La identificación del «episodio temporal principal»** de un documento, de la que depende
   `retrospectivo` (§2.2). En crónicas de repaso o balances anuales puede no haber uno, y la
   regla de excepción que di es discutible. **Los 60 días NO son un umbral ni un criterio:**
   son solo una bandera descriptiva calculada después sobre `dias_acto_publicacion`, y no
   intervienen en ninguna etiqueta.
3. **La granularidad de la acción colectiva.** Resuelta en §3.1 con la regla de cambio
   sustantivo y la marca `ACTO_COMPUESTO`. Sigue siendo el punto donde más desacuerdo espero,
   porque «cambio sustantivo» exige juicio.
4. **Correferencia entre documentos**: es la parte más costosa y la más propensa a que un
   anotador simplemente no la busque. Las instrucciones exigen una pasada final dedicada.

---

## 9. Versionado

Este archivo es `v1.2`, y es la versión que se anota. Cualquier modificación posterior a este
congelamiento obliga a crear una versión nueva y a **seleccionar una muestra nueva**: no se
re-anota la misma muestra con reglas cambiadas. `v2` sigue reservado para la revisión posterior
a la reunión de reconciliación. El
hash de esta versión está en `FREEZE_MANIFEST_MINIPILOTO.txt` y debe validarse **sobre el blob
de Git**, no sobre la copia de trabajo (ver §5.1 del README del repositorio).

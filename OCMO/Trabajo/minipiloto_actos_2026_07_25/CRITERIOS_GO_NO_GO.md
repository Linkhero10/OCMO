# Criterios go / no-go del mini-piloto

**Preinscritos.** Se firman antes de anotar y se cumplen. Ningún umbral se ajusta después de ver
los datos; si alguno resulta mal calibrado, eso se declara como aprendizaje y se aplica a la
etapa 2, no a esta corrida.

**Advertencia sobre el estatus de estos números.** No son universales ni están tomados de un
estándar del campo: no existe un benchmark de anotación de actos contenciosos en prensa en
español contra el cual calibrarlos. Son **puertas de decisión razonadas**, elegidas por analogía
con umbrales habituales en correferencia y en fiabilidad de codificación, y su función es
impedir que la decisión se tome mirando los resultados. Si el mini-piloto muestra que un umbral
era irreal, se documenta y se corrige **para la etapa 2**.

---

## 0. Los tres niveles de resultado

Todo resultado del mini-piloto cae en **uno y solo uno** de estos tres niveles. La distinción es
la estructura de decisión del experimento: no hay un continuo entre «pasa» y «no pasa».

| Nivel | Qué significa | Qué se hace |
|---|---|---|
| **A — Éxito** | Todas las puertas de §1 se cumplen **y** ninguna regla de §2 se activa | Se congela `v2` con las correcciones de la reconciliación y se ejecuta la etapa 2 |
| **B — Zona intermedia** | Alguna puerta falla, pero por encima de los umbrales terminales de §4 y sin activar §2 | **El instrumento se revisa**, no el objeto. Se corrige el codebook, se selecciona **muestra nueva** y se repite el mini-piloto. Nunca se re-anota esta muestra |
| **C — Terminal para esta corrida** | Se cumple alguna condición de §4, o §2 se activa sobre una categoría central | **Detiene la arquitectura actual y cuestiona la unidad de acto.** Obliga a revisar la evidencia antes de continuar. **No** equivale por sí solo a abandono definitivo: ver §4.b |

Los tres niveles están definidos por umbrales numéricos preinscritos: **A** en §1, **B** entre
los umbrales de §1 y los de §4, **C** en §4. La frontera entre B y C es lo que distingue «el
instrumento está mal hecho» de «el objeto no es medible en prensa», y esa distinción **no la
decide la métrica sola**: la decide la métrica junto con las bitácoras y la reunión de
reconciliación (§4, nota final).

---

## 1. Puertas principales — nivel A

| # | Componente | Métrica | Puerta |
|---|---|---|---:|
| P1 | Detección de menciones | F1 con solapamiento ≥1 carácter | **≥ 0,75** |
| P2 | Estatus realizativo | α de Krippendorff | **≥ 0,67** |
| P3 | Clase de acto | α de Krippendorff | **≥ 0,67** |
| P4 | Fecha del acto | exactitud a ±7 días | **≥ 0,80** |
| P5 | Retrospectividad | F1 | **≥ 0,70** |
| P6 | Correferencia | CoNLL F1 | **≥ 0,65** |

**Se reportan las seis siempre, se cumplan o no.** Es posible —y sería informativo— que la
detección funcione y la correferencia no.

---

## 2. Regla contra el promedio tranquilizador

> **G7 — Ninguna media global puede compensar el fracaso de `realizado`, `anunciado`, los
> documentos sin nombre de proyecto o los conflictos territoriales difusos.**

Estas cuatro son las categorías **sustantivamente centrales** del experimento, y su fracaso no
es compensable por ningún promedio. Aunque P2 y P3 se cumplan en agregado, la corrida **no
alcanza el nivel A** si se da cualquiera de estas:

| Categoría central | Condición que la descalifica | Por qué es central |
|---|---|---|
| **`realizado`** | α uno-contra-resto **< 0,50** | Sin distinguir qué ocurrió, no hay actos |
| **`anunciado`** | α uno-contra-resto **< 0,50** | La distinción acto/anuncio funda toda la temporalidad del modelo |
| **Documentos sin `llm_project_name`** (estrato E5) | métrica **más de 0,25 por debajo** de la global, con n ≥ 10 | Si la anotación solo funciona donde hay proyecto nombrado, la arquitectura hereda el sesgo de representación que este proyecto le reprochó al corpus |
| **Conflictos territoriales difusos** (estrato E6, Quintero) | ídem | Es el caso sin titular único ni proyecto central: si falla, el modelo solo sirve para conflictos proyecto-céntricos |

Adicionalmente, y con el mismo efecto: el α uno-contra-resto de `decision_institucional` o de
`accion_colectiva` **< 0,50**, porque son las dos clases que sostienen respectivamente la vista
institucional y la contenciosa.

**Efecto de activar G7:** si la categoría afectada es `realizado` o `anunciado`, el resultado es
**nivel C** (terminal para la temporalidad). Si es un estrato (E5/E6) o una clase, el resultado
es **nivel B**: el instrumento se revisa y se repite con muestra nueva.

---

## 3. Consecuencias por resultado — asignación al nivel A, B o C

| Resultado | Decisión |
|---|---|
| **Las seis puertas y G7 se cumplen** | **NIVEL A — GO.** Se congela `codebook_v2` con las correcciones de la reconciliación y se ejecuta la etapa 2 (100–150 documentos) |
| **Fallan P4 o P5, el resto pasa** | **NIVEL A PARCIAL — GO.** La capa de actos es medible pero **la temporalidad fina no**. Se abandonan latencia, reactivación y cierre como salidas del sistema. La etapa 2 se ejecuta sin ellas y el proyecto declara que no puede fechar actos con prensa |
| **Falla P6, el resto pasa** | **NIVEL A PARCIAL — GO.** Los actos se detectan pero no se unifican entre documentos. El log centrado en objetos no puede construirse sobre actos correferidos; se retrocede a menciones como unidad y se declara la limitación |
| **Falla P2 o P3** (α < 0,67) **sin activar G7 ni A2** | **NIVEL B — REPARAR Y REPETIR.** El eje o la tipología no están bien especificados, pero el desacuerdo no está concentrado en una categoría central ni es tan bajo como para condenar el constructo. Se corrige el codebook con las causas de la reconciliación, se selecciona **muestra nueva** y se repite el mini-piloto. Esta fila cubre el rango 0,45 ≤ α < 0,67 en estatus y 0,50 ≤ α < 0,67 en clase |
| **Falla P1 (F1 < 0,75) pero ≥ 0,60** | **NIVEL B — REPARAR Y REPETIR.** El desacuerdo es probablemente de granularidad de span. Se corrige el codebook, se selecciona **muestra nueva** y se repite el mini-piloto. No se re-anota esta muestra |
| **Falla G7 en `realizado`/`anunciado`** | **NIVEL C — NO-GO de la temporalidad**, aunque el resto pase. Es el núcleo del eje realizativo |
| **Falla G7 en E5 (sin proyecto) o E6 (territorial difuso)** | **NIVEL B — REPARAR Y REPETIR.** La anotación funciona, pero solo donde hay referente nombrado. Hay que reforzar el codebook en esos casos y repetir con muestra nueva que los sobrerrepresente |

---

## 4. Condiciones terminales — nivel C: abandono de la unidad de acto

> Cualquiera de estas **detiene la arquitectura centrada en actos en su forma actual**, pone en
> cuestión la unidad de acto y obliga a revisar la evidencia antes de seguir. Lo que **no**
> autorizan por sí solas es declarar que el acto «no es identificable en prensa»: ver §4.b.

| # | Condición | Por qué es terminal |
|---|---|---|
| **A1** | F1 de detección **< 0,60** | Dos personas competentes, con el mismo codebook y el mismo texto, no coinciden en qué actos hay. Es incompatible con seguir construyendo sobre esta unidad **con este instrumento** |
| **A2** | α de `estatus_realizativo` **< 0,45** | El eje temporal, que es la razón entera de pasar del documento al acto, no es intersubjetivo |
| **A3** | CoNLL F1 de correferencia **< 0,50** con detección aceptable | Los actos se ven pero no se pueden unificar. Sin correferencia no hay proceso: solo hay menciones sueltas, que es lo que ya se tenía con documentos |
| **A4** | La exactitud de fecha a ±30 días **< 0,60** | Ni siquiera con un mes de tolerancia se coincide. La temporalidad, que es el objeto del proyecto, no se recupera del texto |
| **A5** | En la reconciliación, `lectura_distinta_del_texto` explica **> 50 %** de los desacuerdos | El desacuerdo no viene de reglas mejorables sino de que el texto admite lecturas incompatibles. Un codebook v2 no lo arregla |

### 4.b Qué NO autoriza un nivel C con 30 documentos

**Un nivel C detiene, no sentencia.** Con 30 documentos, dos anotadores y una sola versión del
codebook, el experimento **no tiene poder** para demostrar que el acto contencioso no es
identificable en prensa. Confundir «este instrumento, en esta muestra, falló» con «el objeto no
existe como unidad medible» sería el mismo salto inferencial que este proyecto ya tuvo que
retirar dos veces.

**Lo que un nivel C obliga a hacer, en este orden:**

1. **Detener** la construcción de la arquitectura centrada en actos. No se avanza a la etapa 2
   ni al log centrado en objetos.
2. **Revisar la evidencia**: bitácoras, acta de entrenamiento, distribución de causas de
   desacuerdo en la reconciliación, y registro de tiempos. La pregunta es si el fallo viene del
   **codebook**, del **material**, de la **fatiga** o del **objeto**.
3. **Decidir entre dos vías**, con la evidencia a la vista:
   - **réplica** con codebook revisado y **muestra nueva** —la vía por defecto—; o
   - **abandono definitivo** de la unidad de acto, que exige una **invalidación conceptual
     inequívoca**: no un número bajo, sino un argumento de por qué el objeto no puede
     individuarse, sostenido por las bitácoras.

**El abandono definitivo requiere la réplica**, salvo invalidación conceptual inequívoca. Y solo
después de agotar ese circuito se declara el repliegue al documento como unidad observable, con
el estimando redefinido como *contención mediáticamente visible*.

**Corolario para la redacción:** ningún informe derivado de este mini-piloto puede afirmar que
«el acto no es identificable en prensa». La formulación admisible es: *«con este codebook, esta
muestra de 30 documentos y estos dos anotadores, el acuerdo en X quedó en Y, por debajo del
umbral preinscrito Z»*.

---

**A1–A5 se evalúan en conjunto con la bitácora de los anotadores.** Un número por debajo del
umbral acompañado de una bitácora que identifica una regla concreta ausente es un problema de
codebook; el mismo número con bitácoras que describen ambigüedad irreducible del texto es un
problema del objeto. **La distinción la hace la reunión de reconciliación, no la métrica.**

---

## 5. Qué NO cuenta como fracaso

- **Un valor absoluto bajo con techo humano bajo.** No hay sistema evaluado aquí: los dos
  anotadores **son** el techo. Si el acuerdo humano es 0,70, ningún sistema futuro debe
  reportarse contra un ideal de 1,0, y esa cifra es un resultado publicable por sí misma.
- **Alta tasa de `INDECIDIBLE` o `confianza = baja`** si viene acompañada de bitácoras
  coherentes. Indica un codebook incompleto, que es reparable, y es preferible a un acuerdo alto
  obtenido forzando categorías.
- **Desacuerdo concentrado en un estrato con n pequeño.** Se reporta con su n y no se convierte
  en conclusión.
- **Que un anotador produzca más menciones que otro**, si el emparejamiento muestra que las
  extra son de granularidad más fina y no menciones distintas. Se reporta como diferencia de
  granularidad, no como error.

---

## 6. Qué invalida la corrida (distinto de fracasar)

Si ocurre cualquiera de estas, la corrida se declara **inválida** y se repite con muestra nueva.
No se reportan sus números «con una advertencia».

1. El codebook se modificó después del congelamiento por hash.
2. Un anotador tuvo acceso a las respuestas del otro antes de entregar.
3. Un anotador usó un LLM para producir o revisar anotaciones.
4. Se reutilizó una sal o un mapa de cegamiento de una corrida anterior.
5. Las hojas de respuestas se escribieron en una ruta compartida.
6. Se calcularon métricas antes de completar las validaciones del esquema, y se ajustó algo en
   función de ellas.

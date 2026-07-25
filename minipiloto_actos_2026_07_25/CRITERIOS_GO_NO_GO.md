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

## 1. Puertas principales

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

> **G7 — Ninguna media global puede ocultar el fracaso sistemático de una categoría
> sustantivamente central.**

Aunque P2 y P3 se cumplan en agregado, la corrida **no pasa** si se da cualquiera de estas:

- El α **uno-contra-resto** de `realizado` o de `anunciado` es **< 0,50**. Son la distinción que
  funda toda la temporalidad del modelo: si no se distingue el acto del anuncio, no hay capa de
  actos, por bueno que sea el promedio.
- El α uno-contra-resto de `decision_institucional` o de `accion_colectiva` es **< 0,50**. Son
  las dos clases que sostienen, respectivamente, la vista institucional y la contenciosa.
- Un estrato de `PLAN_ANALISIS_FIABILIDAD.md` §6 con n ≥ 10 menciones emparejadas queda **más
  de 0,25 por debajo** de la métrica global correspondiente. En particular se vigilan E5 (sin
  nombre de proyecto) y E6 (territorial difuso): si la anotación solo funciona donde hay
  proyecto nombrado, se reproduce el sesgo de representación que este proyecto documentó en el
  corpus, y la arquitectura heredaría el defecto que pretendía corregir.

---

## 3. Consecuencias por resultado

| Resultado | Decisión |
|---|---|
| **Las seis puertas y G7 se cumplen** | **GO.** Se congela `codebook_v2` con las correcciones de la reconciliación y se ejecuta la etapa 2 (100–150 documentos) |
| **Fallan P4 o P5, el resto pasa** | **GO PARCIAL.** La capa de actos es medible pero **la temporalidad fina no**. Se abandonan latencia, reactivación y cierre como salidas del sistema. La etapa 2 se ejecuta sin ellas y el proyecto declara que no puede fechar actos con prensa |
| **Falla P6, el resto pasa** | **GO PARCIAL.** Los actos se detectan pero no se unifican entre documentos. El log centrado en objetos no puede construirse sobre actos correferidos; se retrocede a menciones como unidad y se declara la limitación |
| **Falla P2 o P3** (α < 0,67) **sin activar G7 ni A2** | **REPARAR Y REPETIR.** El eje o la tipología no están bien especificados, pero el desacuerdo no está concentrado en una categoría central ni es tan bajo como para condenar el constructo. Se corrige el codebook con las causas de la reconciliación, se selecciona **muestra nueva** y se repite el mini-piloto. Esta fila cubre el rango 0,45 ≤ α < 0,67 en estatus y 0,50 ≤ α < 0,67 en clase |
| **Falla P1 (F1 < 0,75) pero ≥ 0,60** | **REPARAR Y REPETIR.** El desacuerdo es probablemente de granularidad de span. Se corrige el codebook, se selecciona **muestra nueva** y se repite el mini-piloto. No se re-anota esta muestra |
| **Falla G7 en `realizado`/`anunciado`** | **NO-GO de la temporalidad**, aunque el resto pase. Es el núcleo del eje realizativo |

---

## 4. Condiciones de abandono de la unidad de acto

> Cualquiera de estas obliga a **replegarse al documento como unidad observable** y a redefinir
> el estimando del proyecto como *contención mediáticamente visible*, no como contención.

| # | Condición | Por qué es terminal |
|---|---|---|
| **A1** | F1 de detección **< 0,60** | Dos personas competentes, con el mismo codebook y el mismo texto, no coinciden en qué actos hay. No es un problema de reglas: el objeto no es identificable en prensa |
| **A2** | α de `estatus_realizativo` **< 0,45** | El eje temporal, que es la razón entera de pasar del documento al acto, no es intersubjetivo |
| **A3** | CoNLL F1 de correferencia **< 0,50** con detección aceptable | Los actos se ven pero no se pueden unificar. Sin correferencia no hay proceso: solo hay menciones sueltas, que es lo que ya se tenía con documentos |
| **A4** | La exactitud de fecha a ±30 días **< 0,60** | Ni siquiera con un mes de tolerancia se coincide. La temporalidad, que es el objeto del proyecto, no se recupera del texto |
| **A5** | En la reconciliación, `lectura_distinta_del_texto` explica **> 50 %** de los desacuerdos | El desacuerdo no viene de reglas mejorables sino de que el texto admite lecturas incompatibles. Un codebook v2 no lo arregla |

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

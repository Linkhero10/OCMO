# Preparación de la etapa 2 — gold definitivo

**No ejecutar.** Este documento deja lista la etapa 2 para el momento en que el mini-piloto
pase sus puertas y el codebook llegue a `v2`. Si el mini-piloto no pasa, esta etapa no se
ejecuta tal como está: se rehace o se abandona según `CRITERIOS_GO_NO_GO.md` §3–§4.

---

## 1. Composición de la muestra

**150 documentos**, muestreo estratificado con semilla registrada y lista sellada por hash antes
de abrirse.

| Estrato | n | Origen | Por qué |
|---|---:|---|---|
| Dominga | 25 | CSV de 3.742 | Un proyecto, múltiples arenas institucionales |
| Bocamina / Coronel | 25 | CSV de 3.742 | Un conflicto contencioso con ≥5 expedientes |
| Quintero-Puchuncaví-Concón | 25 | CSV de 3.742 | Conflicto territorial difuso, multiempresa, sin titular único |
| Aleatorio del resto del corpus | 30 | CSV de 3.742 | Impide que el gold funcione solo por la composición de casos elegidos |
| **Sobrerrepresentación sin `llm_project_name`** | **25** | CSV de 3.742 | Es el 20,3 % del corpus y donde se concentra el sesgo de representación documentado. Aquí sube a ~17 % del gold más lo que caiga en los otros estratos |
| **Excluidos por el filtro** | **20** | **Base candidata de 3.909** | **Los negativos no están en el CSV filtrado.** Sin ellos no se puede estimar el falso positivo del filtro ni saber qué tipo de conflicto quedó fuera |

**Ningún documento del mini-piloto entra en la etapa 2.** La lista de los 30 se excluye
explícitamente: ya fueron leídos y su anotación está contaminada por la discusión de
reconciliación.

## 2. Por qué los negativos son imprescindibles

`llm_include` y `llm_contentious_action_present` son **constantes** en el CSV de 3.742: valen
`True` en las 3.742 filas porque el archivo es posterior a un filtro que eliminó los negativos.
Un gold construido solo sobre ese archivo **no puede** medir si el filtro descartó conflictos
reales, y por construcción heredaría cualquier sesgo de selección del filtro.

Los 20 documentos excluidos se toman de
`01_bases_de_datos/03_refiltro_api_qwen_y_base_actual/07_auditoria_y_base_candidata_qwen_2026_06_22.xlsx`
(3.909 documentos, SHA-256 declarado `61D2D01D…`), estratificados por periodo, tipo de medio y
sector, y se mezclan con los positivos **sin marca alguna**: el anotador no debe saber cuáles
fueron excluidos.

Con eso se estima: falso positivo del filtro, falso negativo, y —lo que más importa— si la tasa
de error difiere entre el repertorio institucional y el contencioso, que es la hipótesis
específica sobre el sesgo del corpus.

## 3. Diferencias respecto del mini-piloto

| Aspecto | Mini-piloto | Etapa 2 |
|---|---|---|
| Codebook | `v1` | `v2`, con las correcciones de la reconciliación |
| n | 30 | 150 |
| Doble anotación | 100 % | 100 % en 50 documentos; 1 anotador en los otros 100, con los 50 dobles distribuidos por estrato |
| Negativos | no | 20, de la base candidata |
| Pregunta de transitividad | sobre 3 casos | sobre el gold completo, con más oportunidad de refutación |
| Log de objetos | 3 casos, manual | los 3 casos + una muestra del estrato aleatorio |

**Sobre la doble anotación parcial:** doblar los 150 duplicaría el costo a ~40–60 horas por
persona. Con 50 dobles hay potencia suficiente para estimar fiabilidad y los 100 restantes
aportan volumen de gold. La asignación de cuáles se doblan se sortea con semilla registrada,
**antes** de anotar.

## 4. Presupuesto estimado

Con las cifras que arroje la bitácora del mini-piloto se recalculará. Estimación previa, a
revisar: 150 documentos × ~20 minutos ≈ 50 horas de anotación primaria, más ~17 horas de la
segunda anotación de los 50 dobles, más reconciliación. **Del orden de 2 a 3 semanas-persona.**

## 5. Lo que hay que decidir antes de ejecutarla

1. ~~Si el segundo anotador de la etapa 2 es el mismo del mini-piloto.~~ **DECIDIDO: son los
   mismos dos anotadores en ambas etapas.** Ver §6.
2. Si se paga anotación externa y con qué presupuesto.
3. Si los 20 negativos se anotan con el codebook completo o solo con la pregunta binaria de
   presencia de acto. **Recomendación: solo la binaria**, que es más barata y suficiente para
   estimar el falso positivo del filtro.

---

## 6. Los mismos dos anotadores en ambas etapas — decisión y su declaración

**Decidido:** el mini-piloto y la etapa 2 los hacen **las mismas dos personas**. La razón es no
reintroducir varianza de anotador entre etapas, que confundiría el efecto del codebook `v2` con
el efecto de cambiar de persona.

Esto tiene una consecuencia que **se declara, no se trata como contaminación**, y así debe
escribirse en cualquier publicación:

| Etapa | Qué mide su acuerdo | Cómo debe reportarse |
|---|---|---|
| **Mini-piloto** | Acuerdo **diagnóstico**: dos personas que leen el mismo codebook por primera vez, sin entrenamiento compartido ni reconciliación previa | «Acuerdo inter-anotador antes de entrenamiento, sobre el codebook v1.1» |
| **Etapa 2** | Acuerdo **post-entrenamiento**: las mismas dos personas, tras haber reconciliado 30 documentos y tras el congelamiento de `v2` | «Acuerdo inter-anotador tras entrenamiento compartido y reconciliación de una muestra piloto» |

**Ninguno de los dos es "el" acuerdo del instrumento, y son informativos por razones distintas.**
El del mini-piloto estima cuán autoexplicativo es el codebook para alguien que lo lee en frío —es
la cifra pertinente para que un tercero replique el trabajo—. El de la etapa 2 estima el techo
alcanzable con entrenamiento, que es la cifra pertinente para interpretar el rendimiento de
cualquier sistema automático evaluado contra ese gold.

**Prohibido:** reportar el acuerdo de la etapa 2 como si fuera el de dos anotadores
independientes sin entrenamiento común. Es la misma clase de error que el proyecto ya cometió y
retiró al llamar «evaluadores expertos independientes» a dos modelos de lenguaje.

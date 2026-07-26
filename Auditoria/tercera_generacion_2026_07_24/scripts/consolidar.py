# -*- coding: utf-8 -*-
"""Genera la version consolidada del informe, integrando en el cuerpo las correcciones
de ADENDA_CORRECCIONES_2026_07_25.md. El original se conserva como version historica."""
import io, sys, re

from pathlib import Path as _P
BASE = _P(__file__).resolve().parent.parent   # relativa: sobrevive a la migracion FARO V4
src = str(BASE / 'INFORME_TERCERA_GENERACION_2026_07_24.md')
dst = str(BASE.parent.parent / 'Productos' / 'informe_consolidado' / 'INFORME_CONSOLIDADO_TERCERA_GENERACION.md')

t = io.open(src, encoding='utf-8').read()
subs = []


def rep(old, new, label):
    global t
    assert t.count(old) == 1, f'ANCLA FALLIDA ({t.count(old)} coincidencias): {label}'
    t = t.replace(old, new)
    subs.append(label)


# --- cabecera ---
rep("""> ⚠️ **Este informe tiene una adenda de correcciones fechada el 2026-07-25**""",
    """> ✅ **VERSIÓN CONSOLIDADA.** Todas las correcciones del 2026-07-25 están integradas en el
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
> <!-- adenda original:""",
    'cabecera')

rep("""> Léase junto con ella y con `DESCRIPTIVOS_CORPUS_3742.md`.""",
    """> Léase junto con ella y con `DESCRIPTIVOS_CORPUS_3742.md`. -->""",
    'cierre cabecera')

# --- 1.1 temporal ---
rep("""severo. La segunda explicación es mucho más plausible y la comunidad de los dos regímenes
apunta a una propiedad del índice, no de una campaña.""",
    """severo. **[CD] Datos adicionales acotan el mecanismo pero no lo identifican:** el crecimiento
es sobre todo **compositivo** —los medios distintos activos por año pasan de 12 (2011) a 192
(2025), ×16, mientras los documentos por medio solo pasan de 1,83 a 3,61, ×2— y **no hay
evidencia de decaimiento de enlaces**: la mediana de caracteres del texto recuperado es plana
en veinticinco años (3.208–4.215 según el tramo), de modo que los documentos antiguos que
sobreviven no son de peor calidad que los recientes.

**[INF] Formulación admisible, y es más débil que la tentadora:** *el corpus no permite separar
cambios en la incidencia o saliencia del conflicto de cambios en la probabilidad de recuperación
documental.* No debe afirmarse que el instrumento tiene sesgo de recencia: es una de varias
explicaciones compatibles, junto con la proliferación real de medios digitales chilenos y el
aumento real de saliencia del tema.""",
    '1.1 temporal')

# --- 1.4 codificacion ---
rep("""- **Codificación corrupta.** Columnas `llm_*` y `contenido_completo` contienen U+FFFD
  (pérdida irreversible de UTF-8: «Comit� de Ministros», «contaminaci�n»). Cualquier
  normalización de cadenas opera sobre texto dañado, y la pérdida no es recuperable.""",
    """- **Codificación.** No hay pérdida irreversible: el recuento de U+FFFD es **0** en las ocho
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
  duplicación medible del corpus son **66 títulos normalizados repetidos**.""",
    '1.4 codificacion y campos')

# --- 2.1 dilema ---
rep("""> Si la identidad institucional y la contenciosa son dos particiones del mismo conjunto y
> **ninguna refina a la otra** —el vertedero de cenizas y el cierre de la unidad I son
> expedientes distintos dentro de un solo conflicto; una misma causa puede ser invocada por
> dos luchas distintas—, entonces **no existe ninguna partición única ni ningún árbol de
> particiones anidadas que represente a las dos**. Un árbol exige refinamiento; dos
> particiones cruzadas no lo tienen.""",
    """> Sea `R_c` la identidad contenciosa y `R_i` la institucional.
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
literatura ha planteado, y el piloto puede responderla.**""",
    '2.1 dilema')

rep("""continuidad de expediente. **Ambos tenían razón bajo relaciones distintas, y el instrumento
los obligó a elegir una.** El informe de cierre trataba esto como pregunta empírica abierta
(P1); no lo es.""",
    """continuidad de expediente. **[DT] La formulación admisible es: la divergencia no puede
resolverse sin especificar primero la relación de identidad; los juicios de ambos adjudicadores
son compatibles con relaciones distintas y, por ello, no son directamente comparables.**
Afirmar que «ambos tenían razón» exigiría haber establecido que el instrumento preguntaba por
ambas relaciones, que cada uno aplicó correctamente una relación definida y que había evidencia
textual suficiente; nada de eso está establecido. Aun en esta versión débil, basta para retirar
P1 de la lista de preguntas empíricas: el informe de cierre lo trataba como desacuerdo de hecho
y no lo es.""",
    '2.1 adjudicadores')

# --- 4.1 ARI ---
rep("""**ARI, NMI, pureza y V-measure no están definidas sobre él**. Quien evalúe con ARI está
evaluando otro objeto.""",
    """**ARI, NMI, pureza y V-measure carecen de validez de constructo respecto de él**. Están
perfectamente **definidas** sobre las particiones planas que HEBRA y FTD produjeron, y los
cálculos previos no son inválidos como descripción de esas salidas; lo que no existe es una
extensión estándar de ARI a recubrimientos blandos con solapamiento y anidamiento. Son, por
tanto, descriptivamente válidas para las salidas de ambos sistemas e **insuficientes para
validar el objeto multicapa**.""",
    '4.1 ARI')

# --- 5.4 alcance de la refutacion ---
rep("""**[REC] Conclusión del arbitraje:** la identidad **declarada por clave referencial** no es
viable como columna vertebral en este corpus.""",
    """**[REC] Conclusión del arbitraje, con su alcance acotado:** lo que queda refutado es una
columna vertebral basada **exclusivamente en claves curadas de nombre de proyecto**. Con el
presupuesto de ~600 claves que ARQ_A fijó se cubre el **58,0 %** del corpus, y el techo absoluto
del campo es 79,7 %. **No** queda refutada la identidad declarada por claves referenciales de
**tipos múltiples** —proyecto, expediente, territorio, cuenca, instalación, instrumento, díada
contenciosa, organización—, que es justamente lo que un log centrado en objetos propone y de lo
que dependen L1 y L3 de la arquitectura recomendada.""",
    '5.4 alcance')

# --- 6.1 OCEL ---
rep("""pasan a ser dos proyecciones del mismo log. Es la realización computable del
  `H = (V,P,⊑,T,μ)` de ONTOLOGÍA, y conecta con una literatura (OCEL) con formalismo,
  herramientas y comunidad — lo que hace la contribución citable en vez de idiosincrática.""",
    """pasan a ser dos proyecciones del mismo log. Conecta con una literatura (OCEL) con formalismo,
  herramientas y comunidad, lo que hace la contribución citable en vez de idiosincrática.
  **[DT] Pero OCEL es infraestructura representacional, no una solución ontológica:** aporta
  eventos, objetos tipados, relaciones evento-objeto y objeto-objeto, calificadores y atributos
  variables en el tiempo; **no** aporta la pertenencia graduada `μ`, los recubrimientos blandos,
  la subsunción `⊑`, las relaciones procesuales tipadas ni el manejo de incertidumbre sobre la
  correferencia. Todo eso es extensión que hay que **diseñar y validar encima**, y presentarlo
  como resuelto sería la clase de sobreafirmación que este comité está juzgando.""",
    '6.1 OCEL')

# --- 7.4 criterio de refutacion ---
rep("""**Condición de refutación de mi propia recomendación** —preinscrita, para no repetir el pecado
que el comité está juzgando—: **si la auditoría de L0 muestra que la correferencia de actos no
alcanza un acuerdo inter-anotador de κ ≥ 0,60 sobre 150 clases de acto, la capa de actos no es
medible con prensa española y toda la arquitectura debe replegarse al documento como átomo**,
aceptando explícitamente que el estimando pasa a ser la cobertura y no la contención.""",
    """**Condición de refutación de mi propia recomendación**, preinscrita para no repetir el pecado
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
explícitamente que el estimando pasa a ser la cobertura y no la contención.""",
    '7.4 criterio')

# --- Fase 0 ---
rep("""Auditar `llm_accion` (100 % de cobertura es sospechoso: estimar falsos positivos sobre 200
documentos); auditar `llm_ddo` (¿autoridad emisora o titular?); extraer `fecha_del_acto` +""",
    """Reparar la doble codificación y congelar el corpus con identificadores estables; auditar la
**selección** sobre la base candidata de 3.909 —no sobre este CSV, donde los negativos ya no
están— con 100 positivos y 100 excluidos, estratificados por periodo, tipo de medio y sector;
normalizar el campo multivaluado de acción contenciosa (~1.800 strings, 36,2 % de celdas con
más de una acción); auditar `llm_ddo` (¿autoridad emisora o titular?); extraer `fecha_del_acto` +""",
    'Fase 0')

rep("""y **estimar el modelo de cobertura
del corpus** por ⟨región, periodo, sector⟩.""",
    """y **conseguir un denominador externo de cobertura**
—archivos históricos de medios, Nexis/Factiva, conteos anuales de publicación por medio, GDELT o
muestras retrospectivas manuales—. **[DT] Un modelo de cobertura no puede estimarse con el
propio corpus sesgado**: si no hay denominador externo, no se estima cobertura y se declara el
estimando como *contención mediáticamente visible*.""",
    'Fase 0 cobertura')

# --- jerarquia de afirmaciones al final ---
rep("""por elegir mejor dentro de esa clase sino por salir de ella.""",
    """por elegir mejor dentro de esa clase sino por salir de ella.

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
piloto (`PROTOCOLO_ANOTACION_PILOTO.md`).""",
    'jerarquia final')

t = t.replace('# Tercera generación —', '# Tercera generación (consolidado) —', 1)
io.open(dst, 'w', encoding='utf-8').write(t)
print('Reemplazos aplicados:', len(subs))
for s in subs:
    print('  -', s)
print('\nEscrito:', dst)

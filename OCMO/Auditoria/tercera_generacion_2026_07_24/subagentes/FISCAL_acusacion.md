# ACUSACIÓN DEL FISCAL — HEBRA v2/v3 y FTD-Core v1

Fecha: 2026-07-24. Rol: fiscal de un comité científico adversarial. Producto: acusación razonada y refutable. No propone arquitecturas alternativas ni diseña ontología.

## 0. Reglas de prueba que me impongo

Distingo tres tipos de defecto y solo el tercero prueba mis cargos:

- **(a) defecto de IMPLEMENTACIÓN**: un parámetro, un normalizador, un umbral, una columna sucia. Se corrige sin cambiar la definición del objeto.
- **(b) defecto del INSTRUMENTO DE VALIDACIÓN**: el codebook, la hoja ciega, la unidad de la pregunta, el muestreo. Corrompe la medición, no el objeto medido.
- **(c) defecto CONCEPTUAL**: el objeto que el sistema define no es del tipo del objeto que se pretende reconstruir. Ninguna corrección de parámetros lo arregla.

Criterio de suficiencia que acepto como estándar de prueba para (c): mostrar que la estructura matemática que el sistema produce **no admite** una operación que el objeto social ejecuta de hecho (solapamiento, anidamiento cruzado, bifurcación, fusión, cambio de identidad en el tiempo), o que la única señal que el sistema usa **no es una función monótona** de la identidad de proceso, de modo que ningún umbral sobre esa señal puede ser una regla de decisión válida.

No trato el informe de cierre como autoridad. Lo trato como evidencia y lo ataco donde corresponde (§6).

### 0.1 Qué objeto matemático produce cada sistema (determinación previa, necesaria para todos los cargos)

**HEBRA.** Dos niveles.
- Nivel 1, macrohilo: *"el componente conexo bajo el grafo/umbral congelados de v1, equivalente a la clase DSU"* (`HEBRA_HIERARCHICAL_DESIGN_2026_07_22.md` §1). Objeto: **clase de equivalencia por clausura transitiva** de una relación de similitud umbralizada.
- Nivel 2, subhilo: en v2, `clave_canonica` de un diccionario regex (§2.2); en v3, *"`proyecto_instalacion` ya canonizado como clave de subhilo — sin tabla de regex"* (`GENERAL_EXTRACTOR_DESIGN_2026_07_23.md` §4). Objeto: **clase de equivalencia por igualdad de cadena normalizada** sobre `llm_project_name`.
- Resultado global: un **árbol de dos niveles** sobre documentos (partición anidada), más una clase basura (`SIN_PROYECTO_INSTALACION_IDENTIFICADO`) y, en v2, un mecanismo marginal de multipertenencia (`subhilo_secundario`, §2.3).

**FTD.** Un nivel.
- *"Conserva enlaces sobre umbral y particiona el grafo con Louvain"* (`EXPERIMENT_REPORT_FTD_CORE_2026_07_22.md` §3.4). Objeto: **partición de documentos maximizando modularidad** sobre un grafo de similitud con ventana temporal de 1.095 días.
- El contrato de salida del diseño lo confirma como función, no como relación: *"Asignación documento-trayectoria con margen y estado de abstención"* (`FTD_DOSSIER_AUDITABLE_2026_07_22.md` §11.11.4). Los cuatro estados de §11.10 (enlazado / ambiguo / aislado / fuera de evaluación) no son multipertenencia: son una partición con tres clases basura.

**Consecuencia formal común, que uso en C1, C2, C3 y C4:** ambos sistemas producen **relaciones de equivalencia** sobre el conjunto de documentos (HEBRA, dos anidadas; FTD, una). Una relación de equivalencia es reflexiva, simétrica y **transitiva**, y su partición asociada es **disjunta y atemporal**: el objeto no tiene orden interno, no admite que dos clases se intersequen, ni que una clase se convierta en dos después de una fecha, ni que la pertenencia de un documento cambie según el instante desde el que se mire.

---

# C1. HEBRA es conceptualmente incorrecto

## Tesis

HEBRA no define un proceso: define (i) en el nivel superior, la clausura transitiva de una similitud, que es un artefacto de umbral demostradamente inestable, y (ii) en el nivel inferior, la clase de equivalencia de un **nombre**. La identidad de un proceso social no es una propiedad de su nombre ni de la conectividad de un grafo de similitud; por tanto el objeto "subhilo" no es un proceso, y el objeto "macrohilo" no es un macroproceso.

## Qué evidencia probaría la tesis

1. Que el criterio de identidad de nivel 2 sea exclusivamente el nombre (no un expediente, no un actor, no una fecha, no una secuencia).
2. Que existan pares con **poca** distancia de cadena que deban separarse y pares con **mucha** distancia que deban unirse, en el mismo corpus. Esto probaría la no-monotonía y con ello que el defecto no es de normalización (a) sino de definición (c).
3. Que el nivel 1 se disuelva bajo perturbaciones que un objeto real debería tolerar.
4. Que el sistema no contenga ninguna representación de tiempo dentro de la unidad que llama "hilo".

## Evidencia hallada

**(1) El criterio de identidad de nivel 2 es el nombre, y está escrito así.**
`GENERAL_EXTRACTOR_DESIGN_2026_07_23.md` §2.1: *"`proyecto_instalacion`: `base_key(llm_project_name)`"*; §4: *"Reemplaza la función de `subthread_dictionary.canonicalize()` (v2) por `proyecto_instalacion` ya canonizado como clave de subhilo"*. El informe de cierre lo confirma desde fuera al explicar por qué el Nivel B no podía detectar fragmentación: *"un sistema que agrupa por coincidencia literal de cadena"* (§4.3). Operacionalmente, un subhilo es `GROUP BY base_key(llm_project_name)`.

**(2) No-monotonía demostrada en los datos, con las dos direcciones presentes.**
`OUT_OF_SAMPLE_VALIDATION_V3_2026_07_23.md` §2:
- Dominga: *"dominga (121), proyecto dominga (26), minera dominga (11)"* → tres subhilos que difieren en un determinante o un genérico y son **el mismo objeto**.
- Bocamina: *"«central bocamina», «central termoelectrica bocamina», «bocamina i y ii», «bocamina 1» y «bocamina 2» son, para `base_key()`, cinco cadenas distintas"*, con la observación crítica del propio documento: *"con matices: «Bocamina I» y «Bocamina II» sí podrían ser unidades específicas legítimamente distintas dentro de la misma central"*.
- H0017: *"el mismo complejo se nombra de 11 formas distintas («refineria bio bio», «refineria de enap en hualpen», «refineria de hualpen», «planta de enap en hualpen», «chimenea de enap»…)"*, índice de fragmentación **0,733**.

Junto, esto es una demostración: *"bocamina i"* vs *"bocamina ii"* difieren en un carácter y **deben separarse**; *"chimenea de enap"* vs *"refineria bio bio"* no comparten ningún token y **deben unirse**. No existe umbral, normalizador ni distancia de cadenas que produzca ambas decisiones, porque la relación "mismo proceso" no es monótona respecto de la única señal que v3 usa. La conclusión del propio informe v3 —*"La fragmentación depende de la variabilidad de redacción del `llm_project_name` original, no de una propiedad de v3 en sí"* (§2)— es una autoexculpación inválida: si la unidad de análisis se **define** como la clase de una cadena, la variabilidad de redacción no es una contingencia del insumo, es el objeto.

**(3) El nivel 1 se disuelve bajo perturbación, según la evidencia que HEBRA misma cita.**
`HEBRA_HIERARCHICAL_DESIGN_2026_07_22.md` §1 define macrohilo = componente conexo = *"equivalente a la clase DSU"*. Y §0, tabla y texto: *"DSU no aporta nada a esta pregunta (colapsa todo en una clase y es frágil bajo edge-drop, ARI 0.05 al 10%)"*. Es decir: el documento descalifica DSU como fuente de partición en la misma página en que **define el nivel 1 como DSU**. Un objeto cuya identidad cambia casi por completo (ARI 0,05) al retirar el 10 % de las aristas no es un objeto: es un corte de umbral. Añádase que el nivel 1 es la clausura transitiva de una relación —la similitud semántica— que no es transitiva, con el efecto de encadenamiento clásico del enlace simple.

**(4) Ausencia total de tiempo dentro del "hilo".**
El único campo temporal de v3 es `evento_fase`, y su propio diseño lo retira: *"se aproxima como `f"{familia_procedimiento}::{fecha_iso[:7]}"` … **no es una extracción semántica de fase real** (p. ej. no distingue «primera audiencia» de «sentencia final» dentro de un mismo litigio)"* (`GENERAL_EXTRACTOR_DESIGN` §2.5), y §5: *"`evento_fase` es la categoría más débil"*. La clave de subhilo no contiene fecha, orden ni encadenamiento. Un subhilo es un conjunto **desordenado** de documentos que comparten un nombre. La palabra "hebra"/"hilo" —que denota una secuencia— no describe el objeto producido.

**Tipificación.** (1), (3) y (4) son (c): están en la definición. (2) es (c) por el argumento de no-monotonía; sería (a) solo si existiera alguna normalización capaz de trazar la frontera, y acabo de mostrar que no puede existir sobre esa señal. La calidad de las columnas `llm_*` sí es (a) y no la cuento (§5 del propio diseño la declara heredada y no auditada).

## Mejor defensa posible de HEBRA

> "HEBRA no afirma reconstruir procesos: afirma agrupar por *objeto explícitamente nombrado en el texto*, y lo hace con abstención explícita antes que con asignación inventada (`HEBRA_HIERARCHICAL_DESIGN` §5: *«No pretende resolver el 100% de los documentos en subhilos específicos: la abstención explícita es preferible a una asignación inventada»*). Es deliberadamente parsimonioso y auditable: cada asignación conserva `objeto_original`, `clave_canonica` y `regla_aplicada` (§2.7). La arquitectura de dos niveles se adoptó justamente porque *«un solo nivel no puede representar honestamente esta evidencia»* (§0). Y v2 sí contempla multipertenencia (§2.3) y no fusiona automáticamente los puentes que cruzan subhilos (§2.4), es decir: reconoce sus propios límites y los deja abiertos a revisión humana. El nombre-de-proyecto no es una teoría de la identidad procesual, es un **ancla observable** — la más conservadora disponible."

## Por qué rechazo la defensa

Acepto tres piezas de ella y lo consigno en §7: la abstención explícita, la trazabilidad por regla, y la decisión de dos niveles. Rechazo el núcleo por tres razones.

1. **La defensa cambia el nombre del producto, no su uso.** Si el subhilo es "agrupación por nombre", entonces las cifras de fragmentación, pureza y sobreagregación de HEBRA no son cifras sobre procesos, y el informe de cierre las trata como tales al escribir *"HEBRA sobre-fragmenta"* frente a la ontología (§5.2). No se puede reclamar la modestia de la definición y a la vez el alcance de la conclusión.
2. **El "ancla observable" no es neutral, es un compromiso ontológico**: elegir el proyecto/instalación como ancla decide de antemano que la unidad es un **objeto material-administrativo**, no una disputa. Eso es exactamente lo que el propio informe de cierre reconoce como insuficiente en §5.1.b (*"un conflicto social puede conservar su identidad aunque cambie el expediente"*), y peor: el nombre de proyecto es todavía más estrecho que el expediente.
3. **La multipertenencia sobrevive en v2 y muere en v3.** v3 define la clave de subhilo como un valor único por documento (§4), y la validación registra que la multiasignación de v2 *"solo se había probado con datos sintéticos"* mientras en v3 aparece por organización compartida (`OUT_OF_SAMPLE_VALIDATION_V3` §4). El mecanismo que la defensa invoca no está sostenido por el objeto que v3 define.

## DICTAMEN C1: **PROBADO**

El objeto que HEBRA define no es del tipo del objeto que pretende reconstruir. El nivel 2 es una clase de equivalencia de un nombre, no monótona respecto de la identidad procesual y por tanto no corregible por normalización; el nivel 1 es una clausura transitiva con ARI 0,05 bajo edge-drop del 10 %, condenada por la evidencia que el propio diseño cita; y ninguno de los dos niveles contiene tiempo. Lo que HEBRA hace bien (abstenerse, dejar rastro, no declarar ganador) no toca el cargo.

---

# C2. FTD es conceptualmente incorrecto

## Tesis

FTD define "trayectoria" como una comunidad de modularidad en un grafo de similitud, y "abstención" como escasez de vecindario. Ninguna de las dos es una propiedad del proceso social: la primera es una propiedad del grafo y de la función objetivo, la segunda es una propiedad de la densidad de cobertura del corpus. Un objeto llamado "trayectoria" que no puede bifurcarse, fusionarse, solaparse ni contener orden interno no es una trayectoria.

## Qué evidencia probaría la tesis

1. Que la unidad se defina por una función objetivo topológica, no sustantiva.
2. Que la abstención se defina sobre el grafo y no sobre el documento.
3. Que la agregación de evidencias heterogéneas sea compensatoria (que compartir territorio pueda sustituir a compartir expediente).
4. Que las operaciones que el diseño promete describir (bifurcación, reaparición) no sean representables en el objeto que produce.

## Evidencia hallada

**(1) La unidad es una comunidad de modularidad.** `EXPERIMENT_REPORT_FTD_CORE` §3: *"Conserva enlaces sobre umbral y particiona el grafo con Louvain"*; §5, la selección del umbral es sustantiva y local: *"`.56` retuvo mas documentos, pero unio Bocamina con una trayectoria carbonera amplia … `.58` mantuvo las 53 trayectorias"*, y el propio informe lo declara insuficiente: *"La seleccion sustantiva de `.58` uso inspeccion local y necesita confirmacion en holdout"* (§11). Consecuencia observada, no teórica: 53 trayectorias para 2.241 documentos asignados (§6), con Bocamina colapsado en **una** trayectoria de 146–203 documentos (informe de cierre §5.2/§5.3) frente a los *"≥5 procesos específicos"* que la ontología identifica ahí. Ese colapso es lo que cabe esperar de una función objetivo con límite de resolución sobre un grafo de 48.077 aristas: los subprocesos pequeños no son detectables *como comunidades*, sin importar cuán nítidos sean textualmente. La granularidad del objeto queda fijada por la topología del grafo, no por el objeto social.

**(2) La abstención es escasez de vecindario.** `EXPERIMENT_REPORT_FTD_CORE` §3.5: *"Abstiene documentos con soporte menor a 5 o margen menor a `.02`"*. 1.501 de 3.742 documentos (40,1 %) quedan fuera (§6). Esto no dice "este texto no permite anclar un proceso": dice "este documento tiene menos de 5 vecinos por encima del umbral". Un documento perfectamente explícito sobre Dominga que sea el único de su ventana abstiene; un documento vago rodeado de casi-duplicados se asigna. La abstención de FTD es por tanto una función de la **intensidad de cobertura de prensa**, no de la determinación referencial del texto — precisamente la inversa de la definición que la ontología del informe de cierre da (§5.1, *Abstención*: *"El sistema declara que un documento no permite anclar un proceso específico"*, unidad = *"El documento (nunca el par)"*). Y la señal de sobreabstención (15/20 y 18/20 pares del estrato juzgados `mismo_proceso`, informe §3.3) es consistente con esto: lo que se abstuvo no era indecidible, era poco cubierto.

**(3) Agregación compensatoria de evidencias no conmensurables.** `FTD_DOSSIER_AUDITABLE` §11.7: *"`S(i,j) = ws*semantica + we*entidades + wl*lugares + wa*acciones_objetos + wt*proximidad_temporal`"*. Una suma ponderada hace **sustituibles** entre sí evidencias de tipos ontológicos distintos: con pesos fijos, un par que solo comparte territorio puede alcanzar el mismo puntaje que un par que comparte expediente. El dossier introduce un correctivo —*"Ningun puntaje unico autoriza enlaces si una incompatibilidad fuerte, como territorios y actores mutuamente excluyentes, activa una regla de abstencion"*— pero es una regla de **veto negativo**: bloquea uniones imposibles, no impide que el mismo escalar se alcance por caminos ontológicamente distintos. Esto explica estructuralmente T0092: *"No es un proceso específico ni un macroproceso: es una agregación de campo temático. 165 docs de Bocamina/Coronel, 27 de Ventanas/Puchuncaví (otro complejo), 26 sin ninguno de los dos"* (informe de cierre §5.2).

**(4) Lo prometido no es representable.** `FTD_DOSSIER_AUDITABLE` §11.9 promete describir *"bifurcaciones candidatas"* y *"reapariciones candidatas"*, y §11.2 formula H1 como reconstrucción de *"procesos más coherentes"*. Pero el contrato de salida es *"Asignación documento-trayectoria"* (§11.11.4) y la partición Louvain es disjunta: una bifurcación —una trayectoria que se convierte en dos después de una fecha— no tiene lugar en el codominio. Lo mismo la fusión, el solapamiento y el anidamiento macro/específico. §11.9 puede *anotar* bifurcaciones como metadatos de una comunidad, pero el objeto de primera clase sigue siendo una clase de equivalencia.

**Lo que NO cuento como prueba conceptual, por honestidad:**
- La ventana de 1.095 días como gate de enlace es **(a)**: el dossier la declara *"configurable"* y prevé *"candidatos de reaparicion sujetos a umbral mas estricto"* (§11.7). Residuo conceptual real pero menor: con cualquier ventana fija, la longitud máxima de latencia representable es un parámetro y no un observable, lo que choca con la latencia de Dominga 2018–2020 y su cadena 2017→2021→2023→2024 (informe §5.1).
- El extractor literal demasiado permisivo (*"Cobertura nominal `.9995` … prueban que el extractor literal es demasiado permisivo"*, §11) es **(a)**.
- `PAIR-0004` con cuerpos vacíos, el truncado a 1.000 caracteres, y el codebook de 4 categorías que no representa el nivel intermedio son **(b)**: defectos del instrumento de validación. No los cuento aquí, aunque son graves.

## Mejor defensa posible de FTD

> "FTD es el único de los dos que declara explícitamente que su contribución es *«un cambio de unidad analitica y evaluacion: del topico como agrupacion de vocabulario al proceso como continuidad documentada y temporal, con canales observables, abstencion y falsacion contra trackers tematicos»* (§12.1), y el único que formula una **hipótesis nula** explícita (§11.3) y **preguntas falsables** (§11.4). Se sometió a perturbaciones reales —semillas y edge-drop del 5 %— con ARI 0,868–0,986, y lo interpretó con cautela: *«Esto es mas informativo que repetir una envoltura con semillas internas fijas. No demuestra por si solo identidad social valida»* (§7). Rechazó activamente el atajo que le habría dado mejores métricas internas: *«Louvain + gate BERTopic … Mejor metrica interna, pero deja de ser descubrimiento independiente»* (§4). Documentó su propia evidencia negativa en un apartado titulado así (§11). Louvain es una elección de implementación —el diseño contemplaba dos mecanismos, A y B (§11.8)— y la ventana es configurable. Nada de esto es un error conceptual: es un prototipo estrecho y honesto sobre una apuesta no refutada."

## Por qué la acepto parcialmente

Esta defensa es fuerte y no puedo derrotarla por completo.

- **La apuesta central no está refutada.** H1 (§11.2) no fue falseada: fue **no evaluada**. La condición que el propio dossier fija para combinar (§15.4) y la evaluación en holdout no existen (informe de cierre §8). Un fiscal honesto no puede convertir "no probado" en "conceptualmente incorrecto".
- La abstención **como principio** (*"La cobertura no se maximiza"*, §11.10) es correcta; lo que ataco es su operacionalización.
- La tipificación de evidencia en canales (entidades / lugares / acciones / tiempo) es un avance real sobre el tópico léxico: el defecto no es distinguir canales, es **sumarlos**.

Lo que sí sostengo contra la defensa: la sustitución de "comunidad de modularidad" por "trayectoria" no es un detalle de implementación cuando **el contrato de salida** (§11.11.4) es una asignación funcional documento→trayectoria y **el estado de abstención** (§11.10) es un cuarto valor de esa misma función. La estructura disjunta está en el diseño, no en el código. Y el criterio de abstención por soporte de grafo, aunque escrito en el informe de experimento, es la única operacionalización existente de un principio que el diseño dejó abstracto: mientras no exista otra, la abstención de FTD mide cobertura de prensa.

## DICTAMEN C2: **PARCIAL**

Probado: (i) la unidad producida es una comunidad de modularidad cuya granularidad la fija la topología del grafo y no el objeto social (Bocamina = 1 trayectoria para ≥5 procesos específicos); (ii) la abstención mide densidad de vecindario, no indeterminación documental, e invierte la definición correcta de abstención; (iii) la puntuación suma evidencias no conmensurables, lo que hace estructuralmente esperable una agregación de campo temático como T0092; (iv) bifurcación, fusión y anidamiento no son representables en el objeto de salida.
No probado: que la apuesta conceptual de FTD (enlazar por continuidad observable en vez de seguir tópicos) sea equivocada. Está sin evaluar, no refutada. Por eso el cargo no se prueba en su formulación global.

---

# C3. Ambos están resolviendo el problema equivocado

## Tesis

Ninguno de los dos ejecuta "reconstrucción de procesos". HEBRA ejecuta **resolución de entidades** (canonización de menciones de proyecto a un referente único) más una **clausura transitiva** de similitud; FTD ejecuta **clustering semántico con restricción temporal** más una **detección de comunidades**. Ambas son tareas reconocidas de la literatura, con nombres propios, y ninguna de las dos es reconstrucción de procesos.

## Qué evidencia probaría la tesis

1. Que la operación central de cada sistema sea reducible a una tarea canónica con otro nombre.
2. Que el resultado no contenga ninguna de las estructuras que un proceso exige: orden temporal interno, encadenamiento causal-jurídico, fases, reactivación verificada.
3. Que el problema resuelto no sea un subproblema del problema correcto — porque si lo es, el cargo se degrada a "misnomer" y no a "problema equivocado".

## Evidencia hallada

**(1) Reducción a tareas canónicas.**
HEBRA v3 = `GROUP BY` sobre un nombre canonizado, y su propio diseño lo dice sin adornos: *"el «extractor general» no es un nuevo modelo de NLP ni un diccionario nuevo — es un **mapeo transparente y auditable de estas columnas ya generales a las 5 categorías pedidas**"* (`GENERAL_EXTRACTOR_DESIGN` §1), con normalización de siglas por iniciales (§1) — es un normalizador de referentes, es decir **entity resolution / record linkage**. El componente que decide identidad no es HEBRA: es la anotación LLM upstream que produjo `llm_project_name`, y el diseño lo admite: *"Depende enteramente de la calidad de las columnas `llm_*` ya presentes en el corpus … No se auditó aquí la calidad de esa extracción upstream"* (§5). HEBRA es la capa de agrupación de un sistema de resolución de entidades que no auditó.
FTD = k-NN semántico (48 vecinos) + gate temporal + score ponderado + Louvain (`EXPERIMENT_REPORT_FTD_CORE` §3), es decir **clustering de grafo con restricciones**. Su propia autoevaluación mide el resultado contra BERTopic con ARI/NMI (§6), la métrica de comparación entre particiones: la tarea es de partición.

**(2) Ninguna estructura de proceso en la salida.**
- HEBRA: el subhilo no tiene fecha (C1.4). No hay episodio, ni fase, ni orden.
- FTD: la trayectoria tiene un *"Resumen temporal"* (§11.11.5) y registros de cambios (§11.11.6), lo que es más que HEBRA, pero el objeto asignado sigue siendo un conjunto; el orden es una lectura posterior sobre el conjunto, no parte de su identidad. Ninguno de los dos implementa `Episodio`, `Reactivación`, `Latencia` ni `Cierre` como objetos (ontología del informe §5.1); ninguno aplica la regla de reactivación (*"Hay reactivación si el documento nuevo cita el acto administrativo anterior"*) ni la regla falsable de continuidad (*"La cadena debe sobrevivir al retirar los enlaces que solo se sostienen en similitud semántica"*). Esa última regla no está aplicada a T0092 —figura como pendiente C6 en §10 del informe— lo que significa que **la única trayectoria de 14 años que ambos sistemas exhiben como logro temporal no ha sido sometida a la prueba mínima de que su continuidad no sea artefactual**.

**(3) Pero el problema resuelto **es** un subproblema del correcto.** Aquí mi cargo se rompe parcialmente. Para reconstruir un proceso hay que primero decidir de qué habla cada documento; la resolución de referentes es una etapa necesaria, no una desviación. El informe de cierre no comete el error de negarlo, y su formulación final es más defendible que mi cargo: *"ambos sistemas comparten una carencia ontológica —ninguno representa el nivel intermedio— y esa carencia, no la elección entre ellos, es el problema a resolver"* (§8, cierre).

## Mejor defensa posible

> "Ambos sistemas declaran explícitamente que no reclaman lo que el fiscal les imputa. FTD: *«El nombre es provisional y no debe usarse como afirmacion de originalidad bibliografica»* (§11.1) y *«Sus resultados no demuestran identidad temporal de conflictos; demuestran una particion semantica util»* (§6.1, sobre BERTopic), *«Sin gold, los nombres son descriptores auditables, no etiquetas finales»* (§8); *«Las etiquetas emergencia, expansion, latencia o reaparicion son descripciones operacionales sujetas a reglas, no estados ontologicos universales»* (§11.9). HEBRA: *«No se declara superior a FTD ni a ninguna arquitectura previa»* (§5). Un cargo de "problema equivocado" contra sistemas que preinscribieron sus propios límites es un cargo contra la retórica de terceros, no contra los sistemas. Y resolver referentes es la primera etapa obligatoria de cualquier reconstrucción."

## Por qué la acepto en parte

Acepto que los sistemas no sobreafirmaron su propia naturaleza; la sobreafirmación aparece cuando sus salidas se leen como procesos (y ocurre: §5.2 del informe habla de "sobre-fragmentar" y "sobre-agregar" procesos con base en particiones que no son de procesos). Y acepto que la resolución de entidades es subproblema legítimo.

Lo que sostengo: la **descripción de la tarea** es incorrecta, y esa incorrección tiene consecuencias materiales, no solo nominales. Al llamar "proceso" a la clase de equivalencia, el diseño de ambos sistemas nunca se ve obligado a producir el objeto que falta (episodio, orden, expediente), y toda la maquinaria de evaluación se construye sobre pares de documentos —la unidad natural del clustering— en lugar de sobre secuencias, que es la unidad natural de un proceso. El informe de cierre lo constata sin extraer la consecuencia: *"la abstención de HEBRA v3 es una propiedad por documento, pero el instrumento solo preguntó por pares"* (§4.5). El instrumento pregunta por pares porque el objeto es una relación binaria de equivalencia. La forma del objeto determinó la forma de la evaluación, y ambas excluyeron el tiempo.

## DICTAMEN C3: **PARCIAL**

Probado: que la tarea efectivamente ejecutada es resolución de entidades (HEBRA) y clustering de grafo con restricción temporal (FTD), que "reconstrucción de procesos" es una descripción incorrecta de eso, y que la elección del nombre arrastró la unidad de evaluación (pares) y la exclusión del tiempo.
No probado: que sea el problema *equivocado*. Es un subproblema necesario resuelto bajo un nombre que no le corresponde. Un fiscal riguroso debe reconocer que "resolvieron una etapa y la llamaron el todo" no es lo mismo que "resolvieron el problema equivocado". El cargo cae en su formulación fuerte.

---

# C4. Ambos usan una unidad de análisis equivocada

## Tesis

Dos errores de unidad, uno en el átomo y uno en la clase.
(i) **El átomo es la pieza de prensa**, no el episodio. Con ello, la cobertura mediática entra como si fuera actividad del proceso, y los conjuntos de casi-duplicados se convierten en la estructura dominante de cualquier grafo de similitud.
(ii) **La clase es una partición**, y la identidad de proceso no es una relación de equivalencia: es al menos **dos relaciones que se cruzan** (institucional y contenciosa), más un orden temporal. Ninguna de las dos estructuras que estos sistemas producen —una partición plana (FTD) o un árbol de dos niveles (HEBRA)— puede representar dos particiones cruzadas.

## Qué evidencia probaría la tesis

1. Que el documento se cuente como observación independiente aunque reporte el mismo acto.
2. Que el número de documentos se use como magnitud del proceso.
3. Que existan, en el mismo corpus, dos criterios de identidad que se cruzan sin anidarse.

## Evidencia hallada

**(1) El documento cuenta como observación independiente, y está documentado como problema sin resolver.**
Ontología del informe, fila *Documento*, §5.1: casos limítrofes *"`V3B007`: mismo artículo con dos fechas de captura; `PAIR-0002`: «duplicado sustantivo del mismo evento y texto»"*, y regla provisional: *"Dos registros con texto casi idéntico y misma fecha nominal son **un** documento observado dos veces, no dos observaciones independientes"*. Esa regla **no está implementada en ninguno de los dos sistemas**. En FTD el efecto es directo y mecánico: un acto con 40 notas de prensa produce una camarilla casi completa de 40 nodos con similitud altísima, y la modularidad de Louvain está dominada por ella; un acto con 1 nota produce un nodo con soporte < 5 que **abstiene** por la regla de §3.5. Es decir: la partición de FTD es en parte un mapa de la intensidad de cobertura periodística, y su abstención es su complemento. El mismo mecanismo explica que *"la separación de Bocamina I y II"* desaparezca: no hay diferencia topológica entre 5 procesos de un complejo y 1 proceso muy cubierto.

**(2) El conteo de documentos se usa como magnitud.**
Todas las descripciones sustantivas están en documentos: *"Bocamina/Coronel (203), hidrogeno en Magallanes (185)…"* (`EXPERIMENT_REPORT_FTD_CORE` §8); *"Dominga | 162 docs → 5 subhilos"*, *"T0092 | 203 docs, 2012→2026"* (informe §5.2). Ninguna cifra del corpus es un recuento de episodios. Un proceso con muchos episodios poco cubiertos y un proceso con un episodio muy cubierto son indistinguibles en todo el aparato.

**(3) Dos identidades que se cruzan — la prueba estructural.**
El informe de cierre lo establece él mismo, en §5.1.b, y esta es la pieza más fuerte de toda mi acusación:

> *"**Identidad institucional** (expediente) … **Identidad contenciosa** (conflicto social) … Estos dos tipos **no coinciden**, y esa no-coincidencia explica buena parte de los desacuerdos observados: Dominga tiene una identidad contenciosa clara y una identidad institucional fragmentada en múltiples causas (Comité de Ministros, Tribunal Ambiental, Corte Suprema, Tribunal Constitucional); Bocamina tiene una identidad contenciosa unificada (comunidad vs. Enel) y al menos cinco identidades institucionales."*

De esto se sigue un teorema elemental que el informe no enuncia: si la identidad institucional y la contenciosa son dos particiones distintas del mismo conjunto de documentos y **ninguna refina a la otra** (el vertedero de cenizas y el cierre de la unidad I son expedientes distintos dentro de un solo conflicto; y una misma causa judicial puede ser invocada por dos luchas distintas), entonces **no existe ninguna partición única, ni ningún árbol de particiones anidadas, que las represente a las dos**. Un árbol exige refinamiento; dos particiones cruzadas no lo tienen. Por tanto:
- FTD (una partición) puede representar, en el mejor caso, una de las dos, y no declara cuál.
- HEBRA (dos niveles anidados) puede representar una jerarquía de refinamiento, y las dos identidades reales no forman una.
Esto es independiente de cualquier parámetro, de cualquier normalizador y de cualquier instrumento de validación: es un límite de expresividad de la estructura elegida. Es (c) en forma pura.

**Corolario que explica los datos observados sin recurrir a "error".** El desacuerdo Claude/GPT en la reconstrucción del Nivel B —*"El criterio implícito de Claude es continuidad de actor y sitio (Enel-Coronel); el de GPT, continuidad de expediente"* (informe §9, P1)— no es ruido entre adjudicadores: es **la firma de dos particiones cruzadas obligadas a colapsar en una etiqueta**. Que la divergencia se concentre íntegramente en Bocamina (Claude 8/8, GPT 2/8, informe §4.2) y que Bocamina sea precisamente el caso con 1 identidad contenciosa y ≥5 institucionales es exactamente lo que predice el cargo. El informe lo tiene abierto como P1, es decir, como pregunta empírica; sostengo que no es empírica: **ambas respuestas son correctas bajo relaciones distintas, y el instrumento fuerza una**.

## Mejor defensa posible

> "El corpus es prensa; el episodio no está dado en los datos. El documento es el único átomo observable, y elegirlo es austeridad, no error. En cuanto a la clase: FTD contempla explícitamente estados de ambigüedad (§11.10) y HEBRA v2 contempla multipertenencia (§2.3) y registra los puentes cruza-subhilos en vez de fusionarlos (§2.4). Ambos son intentos deliberados de no forzar la partición. Y la distinción institucional/contenciosa es una propuesta teórica fechada en §5.1.b del informe de cierre —**posterior** a ambos diseños—: no se puede acusar a dos sistemas de no implementar una ontología que se escribió después de ellos."

## Por qué rechazo la defensa

- **Sobre el átomo.** El episodio no está dado, pero es **construible con los mismos insumos**, y la propia ontología da la regla de unión: *"Mismo acto nombrado + ventana temporal corta + mismos actores centrales"* y la regla falsable *"Si un documento se refiere al otro acto como ocurrido «ayer/hoy», ambos pertenecen al mismo episodio"* (§5.1). El corpus tiene fecha al 100 %, actores demandante/demandado y tipo de acción contenciosa al 100 %. La ausencia de una capa de episodios no es una limitación del dato: es una decisión no tomada. Y no es inocua: es la que convierte la densidad de cobertura en estructura del grafo.
- **Sobre la ambigüedad.** Un estado "ambiguo" no es multipertenencia: es una clase basura. No permite decir *"este documento pertenece al expediente E y al conflicto C"*; solo *"no sé"*. No aumenta la expresividad de la estructura.
- **Sobre la cronología de la ontología.** El argumento sería válido para un cargo de negligencia; es irrelevante para un cargo conceptual. Yo no acuso de no haber leído §5.1.b; acuso de que el objeto matemático elegido no puede representar el objeto social, y ese hecho no depende de cuándo alguien lo escribió. Además el fenómeno era observable antes: la divergencia Bocamina de §4.2 y el 50 % de acuerdo en `boundary` (§3.2) son anteriores.

## DICTAMEN C4: **PROBADO**

Probado en ambas mitades. (i) El átomo es la pieza de prensa y no el episodio, la regla de deduplicación que la propia ontología declara no está implementada, y de ello se sigue mecánicamente que la partición de FTD y su abstención son en parte función de la intensidad de cobertura; ninguna cifra del sistema es un recuento de episodios. (ii) La identidad de proceso, según la ontología del propio proyecto, es al menos dos particiones que se cruzan sin refinarse; una partición plana y un árbol de dos niveles son estructuras estrictamente incapaces de representar eso, con independencia de parámetros e instrumentos. La divergencia localizada Claude/GPT en Bocamina es la consecuencia observable predicha.

---

# C5. Ambos confunden entre sí conflicto, expediente, episodio, política pública y territorio

## Tesis

La confusión no es interpretativa: está **codificada**. Hay reglas explícitas que convierten un tipo ontológico en otro, y hay niveles de las jerarquías que contienen simultáneamente objetos de tipos distintos.

## Qué evidencia probaría la tesis

Reglas o etiquetas donde un territorio se use como proyecto, un proyecto como conflicto, una política como unidad del mismo rango que un proyecto, o donde una sola categoría del vocabulario del sistema cubra a la vez territorio, política y campo temático.

## Evidencia hallada

**(1) HEBRA convierte territorio en proyecto, por regla escrita.**
`GENERAL_EXTRACTOR_DESIGN` §2.1: *"`proyecto_instalacion`: `base_key(llm_project_name)`. Si vacío y `llm_main_conflict_place_type` ∈ {mine, thermoelectric, industrial_facility, company_facility} … se usa `base_key(llm_main_conflict_place_name)` como respaldo genérico"*. Y §4: esa misma clave es la clave de subhilo. Cadena completa: **lugar → proyecto → unidad procesual**. Es una conversión de tipo explícita: cuando falta el proyecto, el territorio *se vuelve* el proceso. Que la justificación sea razonable ("el lugar ES la instalación") no la salva: el resultado es que una fracción no medida de los subhilos son territorios con nombre de proceso.

**(2) HEBRA pone una política pública y un proyecto en el mismo nivel jerárquico.**
Los macrohilos son: H0000 = *"estrategia nacional del litio en Chile"* (`HEBRA_HIERARCHICAL_DESIGN` §1) — una **política pública**; H0001 = Dominga — un **proyecto**; H0002 = Fundición Ventanas — una **instalación**; H0005 = Alto Maipo — un **proyecto** (`OUT_OF_SAMPLE_BENCHMARK_REPORT` §3). El nivel 1 de la jerarquía es, por tanto, un contenedor de tipos heterogéneos, y la comparación entre hilos compara una política con un proyecto como si fueran el mismo tipo de cosa.

**(3) Peor: el mismo referente aparece en dos niveles a la vez.**
`OUT_OF_SAMPLE_VALIDATION_V3` §2, H0000: *"44 subhilos … estrategia nacional del litio (43, el label generico), acuerdo codelco-sqm (16), salar futuro (14)…"*. La ENL es simultáneamente el **macrohilo** H0000 y uno de sus 44 **subhilos**, hermano de "acuerdo codelco-sqm". La regla de v2 que prevenía exactamente esto —*"Si el `objeto` normalizado es el macro-label genérico … el documento **no** recibe subhilo propio: queda en abstención de nivel 2"* (`HEBRA_HIERARCHICAL_DESIGN` §2.2.2)— **fue eliminada en v3**, cuya única condición de abstención es el vacío del campo (§4). v3 no perdió precisión: perdió la única salvaguarda de tipo que la arquitectura tenía. Es una regresión ontológica, no un intercambio cobertura/precisión como lo presenta el informe v3 §6.

**(4) HEBRA colapsa dos titulares distintos bajo un topónimo compartido.**
La ontología identifica en Ventanas *"termoeléctrica Ventanas II de AES Andes (**otra empresa**)"* como proceso específico distinto del cierre de la Fundición Codelco (informe §5.2). La clave de subhilo de v3 es el nombre del proyecto/instalación; "Ventanas" es a la vez el complejo de Codelco, la termoeléctrica de AES Andes y la localidad. La confusión conflicto/territorio/titular está en la clave misma.

**(5) FTD funde territorio, política y campo en una sola categoría de su vocabulario.**
La definición de `relacionado`, citada por el informe (§9, P3): *"«relacionado» = «mismo territorio, política o campo, pero identidad procesual insuficiente»"*. Una única etiqueta cubre tres relaciones ontológicamente distintas —co-territorialidad, co-instrumento de política y co-campo temático—, precisamente las tres que la ontología §5.1 separa como *Territorio* / *Macroproceso* / *Campo temático*. **Tipificación honesta: esto es (b)**, un defecto del codebook de validación. Pero tiene un correlato (c) en el modelo: el score `S(i,j)` suma `lugares` y `acciones_objetos` en un escalar (§11.7), de modo que el modelo también trata co-territorialidad y co-instrumento como cantidades intercambiables. El instrumento hereda la confusión del modelo, no la inventa.

**(6) La evidencia empírica de la confusión, en las salidas.**
- T0092: *"No es un proceso específico ni un macroproceso: es una agregación de campo temático … 26 sin ninguno de los dos (Tarapacá, Mejillones, Arauco, Chiloé)"* (informe §5.2). Campo temático presentado como trayectoria de 14 años.
- T0009/T0006: *"La frontera no es ontológicamente interpretable: ambas mezclan Maricunga y Atacama en proporción casi idéntica (35,6 % y 36,4 %)"* (§5.2). Frontera de política cortada por criterio no territorial ni institucional.
- El proxy de sobreagregación de HEBRA v3 se rompe por la misma razón: *"H0001 (Dominga) tiene 4 de sus 5 subhilos marcados con «riesgo» … el proxy de territorio es demasiado sensible a variantes de redacción del propio campo `territorio`"* (`OUT_OF_SAMPLE_VALIDATION_V3` §3). Aquí el territorio también es una cadena, con la misma no-monotonía de C1.
- El desacuerdo de adjudicación se concentra en fronteras que son exactamente fronteras de tipo: *"(T0002, T0115) concentra 6 de los 15 desacuerdos — es decir, la frontera entre «Quintero-Puchuncaví/crisis de contaminación» (**territorio/episodio**) y «Fundición Ventanas» (**instalación/expediente**)"* (informe §3.4), y *"el acuerdo Codelco-SQM / Estrategia Nacional del Litio"* (§3.4.2), que es **expediente contra política**. Los desacuerdos no están distribuidos: caen donde dos tipos ontológicos se tocan.

## Mejor defensa posible

> "Las cinco categorías del fiscal no estaban disponibles como distinciones operativas cuando se construyeron los sistemas; se formularon en §5.1 del informe de cierre, que es explícitamente una propuesta (*«Toda esta sección es una propuesta conceptual»*) y que además reconoce que su propio punto más discutible es justamente uno de estos casos (§7.2: *«el estatus de Bocamina I y II»*). Los sistemas usaron los tipos que el corpus ofrece: proyecto, lugar, actor, acción. El fallback lugar→proyecto está restringido a cuatro `place_type` que **son** instalaciones, y está declarado como respaldo genérico, no como equivalencia. Que una política y un proyecto aparezcan como macrohilos no es confusión: es que el macrohilo se define operacionalmente como componente conexo, sin pretensión de tipo. Y `relacionado` es una categoría de codebook cuyo defecto el informe ya reconoce y propone corregir (C8, C10)."

## Por qué rechazo la defensa

- El argumento "los tipos no estaban disponibles" no aplica al hallazgo (3): la salvaguarda de tipo **existía en v2 y fue eliminada en v3**. Eso no es ignorancia previa de la distinción: es la pérdida deliberada de una distinción que el propio equipo había implementado y justificado por escrito.
- "El macrohilo no pretende tipo" es concesión, no defensa: un nivel jerárquico sin tipo no puede sostener la comparación entre hilos que después se hace, ni la lectura de que H0000 es "un macroproceso genuinamente coherente" (§1 del diseño) mientras H0001 sería un proceso específico. Si el nivel no tiene tipo, sus cifras no son comparables entre hilos.
- El fallback restringido a cuatro `place_type` limita el daño, no lo elimina, y su magnitud **no está medida** en ningún artefacto que haya leído: no hay recuento de subhilos originados por fallback territorial. Es una confusión de tipo cuya frecuencia es desconocida.
- Que el informe reconozca el defecto de `relacionado` y lo mande a C8/C10 confirma el cargo; no lo cierra.

## DICTAMEN C5: **PROBADO**

La confusión está codificada, no inferida: una regla convierte territorio en proyecto y de ahí en unidad procesual (v3 §2.1+§4); el nivel 1 de HEBRA contiene a la vez una política pública y proyectos individuales; el mismo referente (ENL) es macrohilo y subhilo hermano de un contrato específico tras eliminarse en v3 la regla de tipo de v2 §2.2.2; el vocabulario de FTD funde territorio, política y campo en una sola categoría, con correlato en la suma escalar del modelo; y los desacuerdos de adjudicación se concentran empíricamente en fronteras de tipo (territorio/expediente, expediente/política). El único componente que debo tipificar como (b) y no como (c) es la categoría `relacionado` del codebook, y aun así su correlato en `S(i,j)` es (c).

---

# 6. Ataque al propio informe de cierre (obligatorio: es evidencia, no autoridad)

**6.1 Sobreafirmaciones residuales.**
- §4.1 titula *"¿Es reconstruible determinísticamente? Sí, para 48 de 52 pares"* y §6.2 lo declara *"[CD]"*. Pero la regla de reconstrucción se fijó tras observar el patrón de fallo, lo que el propio informe admite solo en §9, P4. Una reconstrucción cuyo mapeo se elige después de ver el fallo no es un cálculo determinista en el sentido epistémico que la etiqueta [CD] promete; es [INF] con una regla justificada. El informe lo sabe y lo deja en dos lugares con estatus distinto.
- §6.3 conserva *"Cualquier tasa derivada es una cota superior condicionada"* pese a que §4.4 y R5 retiraron expresamente "cota superior". Contradicción interna no resuelta entre el cuerpo y la lista de decisiones cerradas.
- §5.2 afirma que HEBRA *"sobre-fragmenta"* y FTD *"sobre-agrega"* leyendo ambas particiones contra la ontología de §5, que es explícitamente *"una propuesta"* (§5, encabezado) y cuyo punto más discutible es Bocamina (§7.2) — el caso exacto sobre el que se apoya el juicio. Es circularidad más suave que la de §3.4.1, pero es circularidad: se mide con una regla cuyo caso decisivo está declarado abierto.

**6.2 Subafirmaciones.** El informe subafirma justo donde tenía el hallazgo más fuerte. §5.1.b establece que hay dos identidades cruzadas y lo cierra con una recomendación tibia (*"Un modelo que solo represente una de las dos fallará sistemáticamente en la otra dirección"*, C10). No extrae la consecuencia formal: **dos particiones cruzadas no admiten representación como partición única ni como árbol**, luego el problema no es "incorporar la distinción a la ontología" (C10) sino que la clase de modelos evaluada —particiones de documentos— es estrictamente insuficiente. Del mismo modo, §9 P1 trata la disputa Bocamina como pregunta empírica pendiente cuando es la manifestación de esa insuficiencia estructural.

**6.3 Lo que el informe hace mejor que mi acusación.** Su §8 y su §11 son ejemplares: retira R1 por circular, R2 por incomparabilidad de kappas, R4 por exceso inferencial, y renombra el arbitraje por cegamiento incompleto (§3.4.3). No he encontrado en él ninguna cifra que no esté acompañada de su condición de validez. Mi discrepancia es de alcance conceptual, no de honestidad métrica.

---

# 7. Qué sobrevive a la acusación

Lista honesta de componentes que **no** conseguí refutar.

### De HEBRA
1. **La abstención explícita como principio y como esquema de datos** (`HEBRA_HIERARCHICAL_DESIGN` §2.5): *"nunca un `null` silencioso"*. Ataqué su unidad y su semántica en FTD; en HEBRA la abstención por ausencia de proyecto identificado es al menos coherente con lo que la clave declara medir.
2. **La trazabilidad por asignación** (§2.7: `objeto_original`, `clave_canonica`, `regla_aplicada`, `fuente`, `bridge_crossings.csv`). Es una propiedad que la mayoría de sistemas de clustering no tiene y que hizo posible esta acusación. No es refutable: es infraestructura epistémica correcta.
3. **La decisión de no adoptar un algoritmo comunitario como verdad** (§2.1, §5), sostenida con evidencia propia (pureza intra máxima ~68 %, fragilidad de Leiden-CPM a la resolución). HEBRA rechazó por razones correctas exactamente la elección que FTD tomó.
4. **La negativa a fusionar automáticamente los puentes cruza-subhilos** (§2.4): tratar una discrepancia como señal para revisión y no como error a corregir en silencio.
5. **La multipertenencia de v2** (§2.3), con el dato nuevo de que se activa con datos reales (`OUT_OF_SAMPLE_VALIDATION_V3` §4, 11 documentos en H0000, tres hilos fuera de muestra, todos vía organización compartida). Es el **único** mecanismo, en cualquiera de los dos sistemas, que escapa a la restricción de partición. Sobrevive intacto y es más importante de lo que sus propios autores creen.
6. **El benchmark fuera de muestra de v2 con resultado 0 %** y su interpretación (§4 de ese informe): distinguir subgeneralización de fragmentación y de sobreagregación, y reportar el fracaso como fracaso. No pude atacar ni el diseño ni la lectura.
7. **La verificación por hash de que v2 no fue modificado** (`OUT_OF_SAMPLE_VALIDATION_V3` §5).

### De FTD
8. **El cambio declarado de unidad analítica** (§12.1) como programa: pasar del tópico-vocabulario al proceso-continuidad. No refutado, no evaluado. Sigue siendo la apuesta correcta a nivel de programa, aunque su operacionalización sea la que ataqué.
9. **La formulación de H0 y de seis preguntas falsables** (§11.3–11.4). Ninguno de los dos sistemas tiene equivalente en HEBRA; ninguna de las seis preguntas es mal planteada.
10. **La tipificación de la evidencia en canales** (`firma(d) = {embedding, fecha, entidades, lugares, acciones, objetos, familia}`, §11.6) con obligación de span textual y prohibición de relleno generativo. Mi cargo es que se suman, no que se distingan. Distinguirlos es correcto y necesario.
11. **La regla de veto por incompatibilidad fuerte** (§11.7 final): que ningún puntaje autorice enlaces si territorios y actores son mutuamente excluyentes. Es una regla no compensatoria, la única presente, y va en la dirección correcta.
12. **La estabilidad bajo perturbaciones reales** (§7: semillas + edge-drop 5 %, ARI 0,868–0,986) y su interpretación restringida (*"No demuestra por si solo identidad social valida"*). Comparado con el ARI = 1 inválido de RollingBERT (§6.2 del dossier) o el ARI 0,05 del DSU de HEBRA, es el único componente con estabilidad demostrada y honestamente acotada de todo el material.
13. **El rechazo del gate BERTopic pese a mejorar las métricas internas** (§4: *"deja de ser descubrimiento independiente"*). Es una renuncia costosa por una razón metodológica correcta.
14. **La documentación de evidencia negativa propia** (§11 completo, incluido *"1.501 abstenciones son una perdida sustantiva, no una virtud automatica"* y *"Algunas trayectorias de larga duracion pueden seguir representando campos de conflicto"*). FTD acusó de T0092 antes que yo.
15. **La lista de componentes pospuestos con condición de reingreso** (§12.3). Es una forma de preinscripción y no encontré cómo atacarla.
16. **La condición para combinar sistemas** (§15.4: holdout que ninguno usó para ajustar, superando a ambos por separado). Es el estándar correcto, y su ausencia de cumplimiento es un hecho, no un defecto del criterio.

### Del aparato metodológico compartido
17. El sellado por hash previo al desciegue, la detección de la contaminación del agente principal, y la identificación del vector de fuga vía `source_id`/`assignments.csv` (informe §1.1–1.3). Nada de esto es refutable y todo es raro de encontrar.
18. El diagnóstico de que el Nivel B fusionaba una pregunta normativa-contrafáctica con una de verificación (§4.3). Es el mejor argumento conceptual del informe y es correcto; lo uso a favor de mis cargos, no contra ellos.

### Y lo que sobrevive contra mí, explícitamente
19. **No refuté que la resolución de referentes sea etapa necesaria** del problema correcto (C3 cae en su forma fuerte por esto).
20. **No refuté H1 de FTD.** Nadie la ha evaluado. Un cargo conceptual contra una hipótesis no evaluada sería un abuso de mi rol.
21. **No probé que combinarlos sea inútil.** Comparto con el informe (§8, R4) que esa afirmación excede la evidencia — y añado que mi propio C4 sugiere lo contrario de forma no trivial: si el problema es que se necesitan dos particiones cruzadas, entonces **dos sistemas con criterios de identidad distintos son materia prima adecuada**, siempre que no se los obligue a converger en una sola partición. Esa es una consecuencia de mi acusación que favorece a los acusados, y debo dejarla escrita.

---

# 8. Cuadro de dictámenes

| Cargo | Dictamen | Núcleo de la prueba | Tipo de defecto |
|---|---|---|---|
| C1 HEBRA conceptualmente incorrecto | **PROBADO** | Identidad = clase de equivalencia de un nombre, no monótona respecto de la identidad procesual (Bocamina I/II vs. chimenea de ENAP/refinería Bío Bío); nivel 1 = DSU con ARI 0,05 bajo edge-drop 10 %; cero tiempo dentro del hilo | (c) |
| C2 FTD conceptualmente incorrecto | **PARCIAL** | Trayectoria = comunidad de modularidad (granularidad fijada por la topología: Bocamina 1 clase para ≥5 procesos); abstención = escasez de vecindario, no indeterminación documental; `S(i,j)` compensatorio; bifurcación/fusión no representables. Pero H1 no está refutada, solo no evaluada | (c), con (a) y (b) descontados |
| C3 Problema equivocado | **PARCIAL** | Es entity resolution (HEBRA) y clustering de grafo con restricción temporal (FTD); "reconstrucción de procesos" describe mal la tarea y arrastró la unidad de evaluación a pares. Pero es un subproblema necesario, no un problema equivocado | (c) en la descripción; el cargo fuerte cae |
| C4 Unidad de análisis equivocada | **PROBADO** | Átomo = pieza de prensa, sin capa de episodio, con regla de deduplicación declarada y no implementada → cobertura mediática entra como estructura; y la identidad procesual son dos particiones cruzadas (§5.1.b) que ni una partición ni un árbol pueden representar | (c) |
| C5 Confusión conflicto/expediente/episodio/política/territorio | **PROBADO** | Regla territorio→proyecto→subhilo (v3 §2.1+§4); política y proyecto en el mismo nivel; ENL como macrohilo y subhilo a la vez tras eliminar la salvaguarda de v2 §2.2.2; `relacionado` = territorio ∪ política ∪ campo; desacuerdos concentrados en fronteras de tipo | (c), salvo el codebook que es (b) |

**Hallazgo conceptual más fuerte de toda la acusación** (C4.3): la propia ontología del proyecto establece que la identidad de proceso son **dos relaciones que se cruzan sin refinarse** —institucional (expediente) y contenciosa (conflicto)—. De ahí se sigue, sin necesidad de ningún dato adicional, que **ninguna partición única ni ningún árbol de particiones anidadas puede representarla**. HEBRA produce un árbol; FTD produce una partición. Ambos son estructuras estrictamente menos expresivas que su objeto, y esa insuficiencia —no un umbral, no un normalizador, no un codebook— es la causa esperable de que el acuerdo entre adjudicadores se derrumbe en el mismo lugar en los dos sistemas (FTD `boundary` 50 %, HEBRA Bocamina 37,5 %) y de que la divergencia Claude/GPT se concentre íntegramente en el caso con una identidad contenciosa y cinco institucionales.

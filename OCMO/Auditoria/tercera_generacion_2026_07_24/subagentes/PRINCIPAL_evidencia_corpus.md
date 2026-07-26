# Evidencia empírica generada por el agente principal sobre el corpus

Fecha: 2026-07-24. Calculado directamente sobre
`01_bases_de_datos/03_refiltro_api_qwen_y_base_actual/06_base_actual_fusionada_3742_incluidas.csv`
(3.742 filas × 75 columnas). Ningún resultado de este archivo proviene de HEBRA, de FTD
ni del informe de cierre: son recuentos reproducibles sobre el corpus base.

Convención: **[CD]** cálculo determinista sobre el CSV; **[INF]** inferencia.

---

## E1. La densidad documental crece ~15× a lo largo del periodo, en ambos regímenes de recolección

**[CD]** Distribución por año (año extraído de `fecha_iso[0:4]`; 17 documentos sin fecha):

| Tramo | Documentos | % acumulado |
|---|---:|---:|
| 2000–2011 | 69 | 1,9 % |
| 2012–2017 | 390 | 12,3 % |
| 2018–2021 | 832 | 34,7 % |
| 2022–2026 | 2.434 | 100 % |

Mediana del año de publicación: **2023**. Solo el **12,3 %** del corpus es anterior a 2018.
2025 solo aporta 919 documentos (24,6 %).

**[CD]** El corpus tiene dos regímenes de recolección (`periodo_scraping`):
`historico_completo` (1.570) y sin etiqueta (2.172). **La pendiente creciente aparece en los
dos**: en `historico_completo`, 40 documentos en 2014 frente a 320 en 2025.

**[INF]** Dos lecturas posibles: (a) el conflicto socioambiental de la transición energética
en Chile se multiplicó ~15 veces entre 2014 y 2025; (b) el instrumento de recolección
—scraping sobre índices de buscador— tiene sesgo de recencia severo (decaimiento del índice,
link rot, medios digitales fundados recientemente). La segunda es mucho más plausible, y el
hecho de que la pendiente sea común a ambos regímenes apunta a una propiedad del índice, no
de una campaña concreta.

**[INF] Consecuencia metodológica, que es la más grave de todo este archivo:** los recuentos
de episodios por año **no son comparables a lo largo del periodo**. Toda medición de
*intensidad*, *silencio*, *latencia* y *reactivación* está confundida con la probabilidad de
recuperación del documento, que cambia con el año. Un "silencio de 2018 a 2020" en una
trayectoria puede ser silencio del proceso o del índice, y este corpus **no contiene la
información necesaria para distinguirlos**. Una trayectoria descrita como "de 14 años"
(T0092: 203 documentos, 2012→2026) tiene casi toda su masa documental en los últimos cuatro.

---

## E2. La clave por nombre de proyecto está sobre el filo entre fragmentar y sobreagregar

Este es el mecanismo de agrupamiento de HEBRA v3 (`base_key(llm_project_name)` como clave de
subhilo). Se replicó con normalización determinista (minúsculas, sin tildes, sin puntuación).

**[CD] Con coincidencia exacta de cadena normalizada:**

| Métrica | Valor |
|---|---:|
| Cobertura (`llm_project_name` no vacío) | 79,7 % (2.981 docs) |
| Grupos distintos | **1.409** |
| Grupos de tamaño 1 | **1.071 (76,0 % de los grupos)** |
| Grupos con ≥10 documentos | 37 (cubren 959 docs) |
| Tamaño mediano de grupo | 1,0 |

**[CD] Fragmentación por variante de cadena, visible en los grupos mayores:**
`dominga` (124) y `proyecto dominga` (27) son grupos distintos; `alto maipo` (81) y
`proyecto hidroelectrico alto maipo` (21); `faro del sur` (21) y `parque eolico faro del sur`
(12); `bocamina ii` (25) y `bocamina i` (15).

**[CD] Qué pasa al corregirlo con una regla razonable.** Se fusionaron claves cuyo núcleo de
tokens (quitando genéricos: "proyecto", "central", "parque", "minera", "eolico", …) es
subconjunto del núcleo de otra clave, con cierre transitivo — la forma mínima de convertir la
relación en una partición:

| Métrica | Valor |
|---|---:|
| Grupos: 1.409 → | **575** (−59,2 %) |
| Claves absorbidas | 834 (59,2 %) |
| Documentos afectados | 1.958 (**65,7 %** de los docs con proyecto) |
| Grupos de tamaño 1 tras la fusión | 377 (65,6 %) |

**[CD]** Y sobreagrega de forma manifiesta: el grupo mayor pasa a ser
`central a carbon ventanas i` con **379 documentos**, y `modificaciones proyecto pascua lama`
con **259** — muy por encima de cualquier lectura sustantiva de esos casos.

**[INF]** El resultado no es que el umbral esté mal calibrado. Es que **la identidad por
nombre no admite calibración**: la coincidencia exacta fragmenta (76 % de grupos unitarios,
Dominga partido en dos), y cualquier relajación necesita **cierre transitivo** para producir
una partición, y el cierre transitivo encadena `A⊂B`, `B⊂C` hasta colapsar complejos
industriales enteros. El filo entre 1.409 y 575 grupos no tiene un punto estable en medio;
el 65,7 % de los documentos cambia de grupo entre ambos extremos. Esto es una propiedad de
usar un nombre como criterio de identidad, no de esta implementación.

---

## E3. La abstención por falta de proyecto no es aleatoria: es sistemáticamente sociológica

761 documentos (20,3 %) no tienen `llm_project_name`. En HEBRA v3 esos documentos abstienen
(`SIN_PROYECTO_INSTALACION_IDENTIFICADO`). **[CD]** No están repartidos al azar:

**Por tipo de conflicto** (categorías con n≥40, tasa de ausencia de proyecto):

| Tipo de conflicto | Sin proyecto | n |
|---|---:|---:|
| contaminación atmosférica | **44,7 %** | 47 |
| contaminación ambiental | **40,7 %** | 59 |
| impacto ambiental y social | 4,0 % | 50 |

**Por escala territorial** (`llm_main_conflict_place_type`):

| Tipo de lugar | Sin proyecto | n |
|---|---:|---:|
| bahía | **47,2 %** | 72 |
| salar | **30,3 %** | 472 |
| localidad | 25,9 % | 1.110 |
| región | 21,0 % | 233 |
| comuna | 14,7 % | 852 |
| mina | 4,4 % | 45 |
| termoeléctrica | 2,0 % | 51 |
| área protegida | 0,0 % | 74 |

**Por repertorio de acción** (`llm_contentious_action_type`):

| Acción contenciosa | Sin proyecto | n |
|---|---:|---:|
| declaración pública | 29,6 % | 81 |
| denuncia pública | 29,6 % | 54 |
| recurso de protección | 28,4 % | 74 |
| denuncia | 28,1 % | 146 |
| protesta | 22,2 % | 108 |
| recurso judicial | 17,4 % | 172 |
| reclamación formal | **6,7 %** | 60 |
| reclamación | **6,6 %** | 76 |

**[INF]** El patrón es coherente y tiene una sola lectura: el nombre de proyecto falta
justamente donde el conflicto **no tiene por objeto un proyecto**. Falta en la contaminación
difusa de una bahía (Quintero-Puchuncaví), falta en un salar (litio), falta en el repertorio
de movilización (protesta, denuncia, declaración) y **no falta** en el repertorio
institucional formalizado (reclamación, 6,6 %) ni cuando el lugar *es* la instalación
(termoeléctrica 2 %, área protegida 0 %).

**[INF] Por tanto la abstención de HEBRA no es prudencia epistémica: es un sesgo de
representación.** Un sistema con clave de proyecto conserva sistemáticamente el lado
jurídico-administrativo del conflicto y descarta sistemáticamente el lado contencioso y el
conflicto de escala territorial difusa — que son precisamente los dos casos sociológicamente
más interesantes del corpus, y precisamente los dos (bahía Quintero-Puchuncaví y salares del
litio) donde el informe de cierre documenta que se concentran los desacuerdos entre
adjudicadores.

---

## E4. Otros hechos del corpus relevantes para el diseño

**[CD] Concentración de fuentes.** 351 dominios distintos; `dominio_fuente` está ausente en
1.106 documentos (29,6 %). Entre los identificados, el más frecuente es **terram.cl (223)** —
publicación de una ONG ambiental, no un medio de prensa general — seguido de latercera.com
(168), biobiochile.cl (146) y elciudadano.com (142). Los diez primeros concentran el 57,7 %.

**[INF]** El medio más representado del corpus es un actor del propio campo en disputa. Esto
sesga hacia el encuadre ambientalista y hacia la cobertura de hitos institucionales
(resoluciones, recursos), que es lo que ese tipo de publicación sigue de forma sistemática.

**[CD] Duplicados.** 3.676 títulos normalizados únicos de 3.742 → 66 duplicados de título.

**[CD] Longitud de texto.** `contenido_completo`: mediana 3.750 caracteres, media 5.319,
mínimo 3, máximo 32.767 (truncamiento en el límite de celda de Excel). 62 documentos (1,7 %)
tienen menos de 300 caracteres.

**[INF]** El máximo exactamente en 32.767 indica truncamiento por el límite de celda de
Excel en el pipeline de construcción del CSV, no por una decisión metodológica.

**[CD] Codificación.** Varias columnas `llm_*` contienen mojibake (`contaminaci�n`,
`recurso de protecci�n`), es decir, pérdida de codificación UTF-8 en el corpus base. Afecta a
la normalización de cadenas de cualquier sistema que use esos campos como clave.

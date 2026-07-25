# Tercera generación — reconstrucción de procesos socioambientales desde prensa

Revisión científica adversarial e independiente de dos propuestas metodológicas previas
(HEBRA y FTD-Core) y diseño desde cero de una arquitectura para reconstruir procesos
socioambientales largos a partir de noticias de prensa chilena (2000–2026, transición
energética).

El encargo no era mejorar los sistemas existentes sino intentar destruirlos y, solo después,
construir. Este repositorio contiene el resultado completo, incluidos los errores propios que
se detectaron y se retiraron por el camino.

## Por dónde empezar

| Documento | Para qué |
|---|---|
| **[`INFORME_CONSOLIDADO_TERCERA_GENERACION.md`](INFORME_CONSOLIDADO_TERCERA_GENERACION.md)** | **Versión de uso.** Todas las correcciones integradas en el cuerpo. Es el documento para reuniones, tesis o envío a terceros |
| [`PROTOCOLO_ANOTACION_PILOTO.md`](PROTOCOLO_ANOTACION_PILOTO.md) | El siguiente producto ejecutable: la puerta go/no-go que decide si la arquitectura sigue adelante |
| [`DESCRIPTIVOS_CORPUS_3742.md`](DESCRIPTIVOS_CORPUS_3742.md) | Estadísticos descriptivos completos del corpus, reproducibles con `scripts/descriptivos.py` |
| [`INFORME_TERCERA_GENERACION_2026_07_24.md`](INFORME_TERCERA_GENERACION_2026_07_24.md) | Versión histórica, con sus errores originales |
| [`ADENDA_CORRECCIONES_2026_07_25.md`](ADENDA_CORRECCIONES_2026_07_25.md) | Registro de correcciones: qué se retiró, por qué, y respuesta a la auditoría externa |
| [`subagentes/`](subagentes/) | Los siete informes especializados en que se apoya la síntesis |

## El argumento central

La identidad de un proceso socioambiental tiene dos formas que no coinciden: la **institucional**
(continuidad de un expediente) y la **contenciosa** (continuidad de una disputa entre las mismas
partes por el mismo bien). De ahí se sigue un dilema:

- si la identidad contenciosa es una relación de equivalencia que no refina a la institucional
  ni es refinada por ella, ninguna partición única ni ningún árbol de particiones anidadas
  representa a las dos;
- si no es transitiva, no induce partición alguna, y una partición es todavía menos adecuada.

**En ambas ramas, una partición de documentos es insuficiente.** FTD produce una partición;
HEBRA, un árbol de dos niveles. Ambos son estructuras estrictamente menos expresivas que su
objeto, y eso explica —sin datos adicionales— que el acuerdo entre adjudicadores se derrumbe en
el mismo lugar en los dos sistemas.

## Evidencia empírica propia sobre el corpus

Calculada directamente sobre el corpus base, no heredada de ninguno de los dos sistemas:

- **La temporalidad no está identificada.** El 65 % del corpus es 2022–2026 y solo el 12,3 % es
  anterior a 2018. El corpus no permite separar cambios reales de incidencia o saliencia de
  cambios en la probabilidad de recuperación documental. Intensidad, latencia, cierre y
  reactivación no son estimables sin un segundo marco de observación.
- **La identidad por nombre de proyecto no tiene punto de calibración.** Coincidencia exacta:
  1.409 grupos, 76 % unitarios. Fusión mínima con cierre transitivo: 575 grupos, pero un grupo
  absorbe 379 documentos. Entre ambos extremos se mueve el 65,7 % del corpus.
- **La abstención por falta de proyecto no es aleatoria.** Falta en bahía (47,2 %), salar
  (30,3 %) y repertorio de movilización, y no falta en el repertorio institucional formalizado.
  Es un sesgo de representación, no prudencia epistémica.
- **Los campos `llm_*` de «tipo» no son taxonomías.** 1.913 valores distintos en el campo de
  acción contenciosa, y el 36,2 % de las celdas contiene varias acciones a la vez — evidencia
  interna de que la relación documento→acto es de muchos a muchos.

## Jerarquía de afirmaciones

Rige el proyecto de aquí en adelante y sirve para no volver a confundir teoría, arquitectura y
evidencia:

| Estatus | Afirmación |
|---|---|
| **Razonablemente establecido** | Una única partición documental es insuficiente para representar a la vez ambas identidades |
| **Hipótesis representacional fuerte** | Un log centrado en objetos con múltiples vistas las representa mejor |
| **Hipótesis empírica no probada** | Los actos y objetos pueden extraerse con fiabilidad suficiente de este corpus |
| **Hipótesis causal más exigente** | Un modelo mediático más anclas institucionales permite inferir estados latentes |

Solo la primera está cerca de estar demostrada.

## Reproducibilidad

```bash
python scripts/descriptivos.py   # regenera DESCRIPTIVOS_CORPUS_3742.md
python scripts/consolidar.py     # regenera la versión consolidada desde la histórica
```

Ambos scripts leen rutas locales al corpus, que **no** se incluye en este repositorio.

## Qué no está aquí

El corpus de noticias, las claves selladas de las validaciones previas y cualquier dato
personal. Este repositorio contiene documentos metodológicos y los scripts que producen sus
cifras.

## Convención epistémica

Heredada del informe de cierre del proyecto y mantenida en todos los documentos:
**[EV]** evidencia observada · **[CD]** cálculo determinista reproducible · **[INF]** inferencia
· **[DT]** decisión teórica · **[REC]** recomendación.

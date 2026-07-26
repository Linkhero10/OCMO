# OCMO v1.3 - Diseño del piloto rápido IA-first

**Fecha:** 2026-07-26
**Estado:** aprobado por Felipe; especificación previa a implementación
**Sustituye:** no sustituye ni modifica OCMO v1.2; crea una rama experimental nueva
**Objetivo de decisión:** obtener pronto una señal honesta de si conviene seguir invirtiendo
tiempo y dinero en OCMO.

## 1. Hipótesis

Es posible representar noticias sobre fenómenos sociales como menciones de eventos narrados,
tipificarlas y resolver algunas relaciones entre ellas con acuerdo IA independiente suficiente
para construir y evaluar un primer sistema automático.

La hipótesis puede fallar por componente. El proyecto no presupone que L0, L1 o la biografía
narrativa completa sean viables.

## 2. Alcance

El piloto evalúa únicamente:

1. detección de menciones de eventos narrados;
2. tipificación primaria;
3. atributos mínimos;
4. temporalidad observable;
5. correferencia de eventos;
6. desempeño de baselines automáticos sobre la referencia provisional.

No evalúa aún causalidad, estados latentes, cierre real del conflicto, representatividad de la
prensa, L3, L4 ni portabilidad general.

## 3. Unidad de anotación

La unidad pasa de `mencion_de_acto` a `mencion_de_evento_narrado`.

| `tipo_mencion` | Definición | ¿Recibe `clase_de_acto`? | Papel posterior |
|---|---|---:|---|
| `acto_contencioso` | intervención atribuible orientada a alterar o impedir cambios en una disputa | sí | nodo de acto y relación con objetos |
| `evento_del_mundo` | acontecimiento no necesariamente agentivo que modifica el contexto | no | cambio observable del entorno |
| `estado_o_consecuencia` | condición o resultado persistente descrito por la fuente | no | observación de estado, no acto |
| `discurso_contexto` | opinión, encuadre, diagnóstico o contexto sin acto singular | no | evidencia narrativa, no evento procesual por defecto |

`SIN_EVENTO` queda reservado para documentos sin ninguna mención. `INDECIDIBLE` se conserva
como abstención explícita en `tipo_mencion`; no debe forzarse una clase de acto.

## 4. Preservación

- `Trabajo/minipiloto_actos_2026_07_25/` permanece histórico e intacto.
- v1.3 se implementará en una carpeta nueva.
- No se reutiliza la muestra sellada v1.2.
- No se reetiquetan outputs anteriores.
- Todo artefacto v1.3 tendrá versión, procedencia y SHA-256.

## 5. Muestra rápida

- 15 documentos nuevos y no usados en v1.2.
- 5 documentos por conflicto o familia de caso.
- Cobertura obligatoria: documento con múltiples eventos, estado/consecuencia, evento del mundo,
  discurso contextual, temporalidad retrospectiva y posible correferencia interdocumental.
- La selección se congela antes de generar respuestas o rankings.
- Los campos `llm_*` solo pueden usarse para estratificar candidatos; el texto debe verificar la
  presencia real de cada dificultad antes del sellado, sin asignar etiquetas gold.

## 6. Adjudicación IA

### Roles

1. `AI_A`: primera anotación ciega e independiente.
2. `AI_B`: segunda anotación ciega e independiente.
3. `AI_R`: resolución únicamente de desacuerdos, sin sustituir coincidencias A-B.

Los tres roles deben ejecutarse en tareas nuevas, sin historial de OCMO, FTD o HEBRA. Los
prompts no revelan hipótesis, puertas, resultados esperados ni sistema automático.

### Independencia

- A y B reciben el mismo texto bajo IDs y orden distintos.
- A y B no ven respuestas, justificaciones ni identidad del otro.
- R recibe solo casos discrepantes, las dos decisiones anonimizadas y el texto completo.
- Ninguna respuesta individual se denomina gold.
- La salida integrada se etiqueta `provisional_multi_ai_reference`.

### Revisión de Felipe

Es opcional y solo se solicita si el resultado cae en zona intermedia o si R declara
`indeterminado`. Su ausencia no bloquea: esos casos se conservan como indeterminados y se
excluyen del denominador principal, con sensibilidad contándolos como error.

## 7. Métricas y puertas

Las métricas se calculan por separado; no existe un promedio compensatorio global.

| Componente | Métrica primaria | GO rápido | Zona intermedia | STOP del componente |
|---|---|---:|---:|---:|
| detección | F1 de spans con matching húngaro y solape >=50 % | >=0,75 | [0,60; 0,75) | <0,60 |
| tipo de mención | alpha de Krippendorff nominal | >=0,67 | [0,50; 0,67) | <0,50 |
| clase de acto | alpha, solo actos emparejados | >=0,67 | [0,50; 0,67) | <0,50 |
| fecha | exactitud +/-7 días cuando ambos fechan | >=0,80 | [0,60; 0,80) | <0,60 |
| correferencia | CoNLL F1 sobre namespace alineado | >=0,65 | [0,50; 0,65) | <0,50 |

Además se reportan conteos por categoría, matrices de confusión, IC bootstrap por documento y
resultados dejando indeterminados fuera y como error. Una puerta no se considera superada con
menos de 10 unidades comparables; se declara `no_evaluable`.

### Decisión global

- `GO`: detección y tipo pasan; al menos clase o fecha pasa; correferencia pasa o queda
  evaluable en zona intermedia; al menos un baseline automático supera los triviales.
- `REVISE_ONCE`: ninguna puerta está en STOP, pero una o más quedan intermedias/no evaluables.
  Se permite una única revisión, con muestra nueva.
- `STOP`: detección o tipo cae en STOP, o todos los baselines automáticos no superan reglas
  triviales. Un segundo STOP tras `REVISE_ONCE` archiva la arquitectura experimental.

Si correferencia cae en STOP, OCMO recibe `NO-GO`; puede conservarse un extractor descriptivo de
menciones, pero no se lo denomina continuación de OCMO.

## 8. Baselines automáticos

Se evalúan sobre la misma referencia, sin usarla para seleccionar ejemplos:

1. `B0_reglas`: verbos/eventos, fechas y referentes por reglas transparentes.
2. `B1_ftd`: recuperación semántico-temporal y evidencia tipificada adaptada a menciones.
3. `B2_llm`: extracción JSON estructurada con temperatura fija, esquema validado y citas de span.

Para correferencia se separa recuperación de candidatos y clasificación. Se mide el embudo:

`par verdadero -> candidato -> decisión de enlace -> cadena correcta`.

No se aceptan justificaciones sin offsets verificables. El LLM no actúa como juez de su propia
salida: la referencia A-B-R se congela antes de ejecutar B2.

## 9. Comparación con literatura

No se comparan números entre corpus diferentes. Un claim de superioridad requiere:

- mismo conjunto evaluado;
- misma unidad;
- mismo protocolo de matching;
- mismo denominador;
- baseline reproducido o reimplementado de forma trazable.

El objetivo inicial no es superar el estado del arte universal, sino demostrar valor incremental
sobre B0 y sobre mecanismos equivalentes a FTD/HEBRA en el corpus OCMO.

## 10. Coste y continuidad

Se registran por rol: proveedor/modelo declarado, fecha, tokens si están disponibles, tiempo,
reintentos y fallos de esquema. Los prompts son agnósticos al proveedor; no se exige una versión
comercial específica para reproducir el contrato.

El flujo continúa sin Felipe salvo pérdida de archivos, imposibilidad de acceder a dos familias
de modelo diferentes o violación del cegamiento. La revisión sustantiva humana completa queda
para una fase posterior, solo si el piloto y los baselines entregan una señal favorable.

## 11. Pruebas obligatorias antes de adjudicar

1. v1.2 conserva todos sus hashes.
2. Los 15 documentos no aparecen en v1.2 ni entrenamiento.
3. A y B tienen exactamente los mismos textos con IDs y orden distintos.
4. El mapeo secreto A-B es biyectivo.
5. El esquema prohíbe `clase_de_acto` fuera de `acto_contencioso`.
6. `SIN_EVENTO` no puede coexistir con spans del mismo documento.
7. Las offsets reproducen exactamente el texto.
8. La traducción B->A reescribe menciones y enlaces de correferencia.
9. La métrica de correferencia funciona con namespaces disjuntos.
10. R solo contiene discrepancias A-B.
11. La referencia se sella antes de ejecutar baselines.
12. Cada artefacto tiene manifest y hash.

## 12. Criterio de éxito sustantivo

El piloto justifica continuar únicamente si produce eventos y relaciones verificables que una
agrupación documental no representa, y si al menos un baseline automático recupera una fracción
útil sin contaminación excesiva. Una salida narrativa convincente sin trazabilidad de eventos
no cuenta como éxito.

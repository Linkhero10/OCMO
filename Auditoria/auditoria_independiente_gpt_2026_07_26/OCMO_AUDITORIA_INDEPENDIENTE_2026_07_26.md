# Auditoria independiente de OCMO

**Fecha:** 2026-07-26  
**Autor:** GPT/Codex, independiente del diseno original de OPUS 5  
**Alcance:** arquitectura, mini-piloto L0, contratos, analisis y relacion con FTD/HEBRA.  
**Estado auditado:** `DISEÑADO Y SELLADO, NO EJECUTADO`; no existen anotaciones humanas.

## 1. Veredicto ejecutivo

OCMO no es todavia un modelo de topicos ni un sistema empiricamente superior a FTD o HEBRA.
Es una **hipotesis arquitectonica** y, en su estado actual, un **instrumento humano sellado para
evaluar la medibilidad de L0**: detectar menciones de actos y resolver su correferencia.

El cambio de unidad desde documento a acto es conceptualmente defendible: un documento puede
contener varios actos, un acto puede aparecer en varios documentos y los procesos institucional
y contencioso pueden superponerse sin formar una particion unica. Eso resuelve una limitacion
representacional real de FTD y HEBRA. No demuestra, sin embargo, que OCMO pueda extraer actos,
construir objetos ni reconstruir procesos con fiabilidad.

**Decision de auditoria:** `REVISAR ANTES DE EJECUTAR`. Hay dos defectos bloqueantes en L0:

1. el codebook mezcla actos con estados y discurso sin acto, pese a definir que estos se excluyen;
2. las metricas de correferencia requieren alinear los IDs ciegos de ambos anotadores, pero no
   existe un runner de extremo a extremo que realice y verifique esa traduccion.

Corregirlos ahora no contamina resultados porque aun no hay anotaciones, pero exige versionar,
resellar y aplicar la regla ya preinscrita sobre instrumento revisado y muestra nueva.

## 2. Que hacian FTD y HEBRA

| Sistema | Atomo | Mecanismo | Salida | Fortaleza principal | Limite principal |
|---|---|---|---|---|---|
| FTD-Core v1 | documento | candidatos KNN, evidencia semantica/temporal/tipificada, aristas, Louvain y abstencion por soporte/margen | trayectorias documentales | ingenieria reproducible y enlace temporal-semantico auditable | la comunidad del grafo es un proxy de proceso; no representa solapamientos, bifurcaciones ni dos identidades simultaneas |
| HEBRA | documento | macrohilo por conectividad; subhilo por referente/nombre de proyecto | arbol documental de dos niveles | referentes explicitos, trazabilidad y jerarquia legible | v2 no generalizo fuera de muestra; v3 convierte variantes de nombre en identidad y el chaining puede mezclar |
| OCMO proyectado | acto contencioso | correferencia de actos, log centrado en objetos y vistas multiples | eventos vinculados a varios objetos y procesos | representacion no particional de identidades cruzadas | solo L0 esta disenado; no hay evidencia humana ni implementacion L1-L4 |

## 3. Por que se cambia a OCMO

El expediente de tercera generacion no prueba que FTD y HEBRA sean inutiles. Reconoce que
resuelven subproblemas necesarios, pero que fueron descritos con un alcance mayor que su unidad
permite. La objecion central es correcta: agrupar documentos no equivale a identificar actos,
objetos y procesos. Una misma noticia puede cubrir una decision administrativa, una protesta y
un anuncio corporativo; forzarla a una sola trayectoria o subhilo pierde esa multiplicidad.

La secuencia propuesta es:

1. **L0:** menciones y correferencia del mismo acto;
2. **L1:** log de actos relacionados con multiples objetos;
3. **L2:** vistas institucional y contenciosa, sin exigir que una contenga a la otra;
4. **L3:** vinculacion con registros externos;
5. **L4:** estados latentes y sesgo del canal mediatico.

Solo L0 se encuentra listo en documentos. L1-L4 son hipotesis pendientes.

## 4. Que rescata y que descarta

### Rescata

| Origen | Elemento preservado | Estado real en OCMO |
|---|---|---|
| FTD | evidencia tipificada, incompatibilidades no compensatorias, falsacion preinscrita, estabilidad y evidencia negativa | preservado como principio metodologico; el scorer de FTD no fue incorporado |
| HEBRA | referentes/objetos explicitos, trazabilidad por asignacion, abstencion y prevencion de fusiones silenciosas | preservado como esquema epistemico; el diccionario y el arbol no fueron incorporados |
| Ambos | identidad/enlace documental como subproblema | reconocido como necesario, pero subordinado a una ontologia de actos y objetos |

### Descarta como verdad final

- la particion dura de documentos;
- la comunidad Louvain como identidad del proceso;
- la igualdad de nombre como identidad;
- el chaining automatico como continuidad;
- una jerarquia unica para procesos institucionales y contenciosos.

No reutilizar directamente los algoritmos en L0 es razonable: primero se necesita un referente
humano de acto. Pero descartarlos permanentemente seria un error. Si L0 resulta medible, el
enlace semantico-temporal de FTD debe evaluarse como baseline de candidatos de correferencia y
los referentes tipificados de HEBRA como atributos o restricciones de objetos.

## 5. Fortalezas confirmadas del diseno

1. Separacion explicita entre documento, mencion y acto, con cardinalidad muchos-a-muchos.
2. Cegamiento de dos anotadores humanos, entrenamiento separado y prohibicion de LLM/web.
3. Metricas por componente: deteccion, atributos, tiempo y correferencia; no hay un kappa unico.
4. Emparejamiento de spans por offsets y analisis de sensibilidad.
5. Metricas estandar de correferencia: MUC, B-cubed, CEAF, LEA y CoNLL F1.
6. Puertas preinscritas y G7 no compensatoria para categorias centrales y casos difusos.
7. Abstencion explicita, evidencia textual, confianza y trazabilidad por mencion.
8. Declaracion honesta de que el piloto prueba medibilidad, no rendimiento ni la ontologia total.
9. Separacion entre correferencia de actos y pertenencia a un proceso; no usa cierre transitivo
   para fabricar clases procesuales.
10. El control tecnico disponible supera 134 comprobaciones de consistencia documental.

## 6. Hallazgos criticos

### C1. Frontera incoherente entre acto y no acto - bloqueante

El codebook define el acto como intervencion atribuible y excluye estados, opiniones y eventos
sin agente. Sin embargo, `estatus_realizativo` incluye `estado_o_consecuencia` y
`discurso_sin_acto`, y ordena crear menciones para algunos de esos casos. A la vez,
`clase_de_acto` reserva `SIN_ACTO` solo para documentos sin spans y afirma que un tramo
claramente no-activo no se anota.

El ejemplo `no se anota -> discurso_sin_acto en estatus` es imposible en el esquema: si no se
anota no existe fila donde guardar el estatus. P1 contaria estas filas como menciones detectadas
y P3 obligaria a asignarles una clase de acto o `INDECIDIBLE`, aunque no sean actos.

**Correccion requerida:** escoger y preinscribir una de dos ontologias:

- anotar solo actos y eliminar ambos estatus de las filas de mencion; o
- ampliar la unidad a `evento_narrado`, crear un `tipo_mencion = acto|estado|discurso`, y calcular
  P1/P3 de actos por separado.

La segunda opcion es mas compatible con L4, porque los eventos del mundo y estados pueden
modificar una controversia sin ser actos contenciosos.

### C2. Alineacion de IDs en correferencia - bloqueante

Cada anotador recibe UIDs ciegos diferentes. `emparejar_por_offsets` declara que el llamador debe
traducir B al espacio de A. `metricas_correferencia` intersecta ambas particiones usando un unico
conjunto de IDs. No existe una llamada productiva ni un runner que construya el mapa
`mencion_id_B -> mencion_id_A`, reescriba los enlaces de B y compruebe la biyeccion. La prueba
de integracion usa IDs sinteticos comunes (`ENT-*`), por lo que no reproduce el caso real.

**Correccion requerida:** implementar el runner antes de abrir respuestas reales, con pruebas
sinteticas de namespaces distintos, menciones no emparejadas, cadenas y referencias invalidas.

### C3. Un fallo de P6 no puede denominarse GO de OCMO - mayor

Los criterios llaman `NIVEL A PARCIAL - GO` al escenario donde falla correferencia y se vuelve a
menciones. Eso permite continuar una extraccion descriptiva, pero invalida el nucleo
object-centric: sin actos unificados no hay L1. Debe registrarse como **NO-GO de OCMO y rescate
de la capa de menciones**, no como avance de la arquitectura.

### C4. Falta criterio cuantitativo para decisiones ad hoc - mayor

`decision_ad_hoc` se define como resultado del piloto representacional, pero solo se indica que
una "fraccion alta" implica falta de generalizacion. Sin umbral preinscrito, la decision puede
acomodarse despues de observar resultados.

### C5. L0 no valida automatizacion ni portabilidad - mayor

Incluso un GO perfecto solo demostraria que dos humanos entrenados pueden anotar 30 documentos
de tres conflictos. No prueba extraccion automatica, generalizacion a otro dominio, L1-L4 ni
superioridad frente a FTD/HEBRA. La etapa siguiente necesita un baseline simple, un sistema
automatico separado del gold y una muestra externa por conflicto y por dominio.

## 7. Riesgos no demostrados

1. La muestra de 30 documentos puede dejar categorias con conteos insuficientes; E5 ya admite
   explicitamente esa posibilidad.
2. Los ejes de muestreo dependen parcialmente de campos `llm_*` no validados.
3. Actor y objetos son texto libre: OCMO aun no institucionaliza resolucion de entidades ni IDs
   persistentes de objetos.
4. La exclusión de derrames, sequias y estados puede producir una historia procesual incompleta.
5. Usar los mismos anotadores en piloto y etapa 2 mide aprendizaje del instrumento, no
   generalizacion independiente.
6. L3 puede heredar cobertura desigual de registros oficiales y L4 puede confundir ausencia de
   prensa con inactividad; ambos siguen siendo exploratorios.
7. Los umbrales de las puertas son convenciones razonables para un piloto, no estimaciones de
   potencia ni garantia sustantiva.

## 8. Condiciones para afirmar que es mejor

OCMO solo podra llamarse mejor que los sistemas documentales si supera, en muestras nuevas:

1. fiabilidad humana de L0 y correferencia interdocumental;
2. un baseline de nombres/referentes tipo HEBRA;
3. un baseline de enlace semantico-temporal tipo FTD;
4. calidad de objetos y relaciones L1 con baja tasa ad hoc;
5. utilidad de vistas L2 para preguntas que una particion documental no puede responder;
6. estabilidad, cobertura, abstencion y coste;
7. transferencia a conflictos y a un dominio distinto del socioambiental.

La comparacion no debe preguntar solo quien agrupa mejor documentos. Debe medir si OCMO recupera
actos y relaciones verificables que FTD/HEBRA no pueden representar, sin aumentar de forma
inaceptable errores, costo o decisiones manuales especificas de cada caso.

## 9. Siguiente paso minimo

No ejecutar aun la anotacion. Crear `codebook_v1.3` (o v2), resolver C1, implementar y probar la
alineacion C2, redefinir P6 como puerta de OCMO, fijar el umbral ad hoc y resellar instrumento,
muestra y manifiesto. Despues realizar entrenamiento ciego y recien entonces el mini-piloto.

FTD y HEBRA pueden cerrarse documentalmente en paralelo; su benchmark no valida OCMO. Sus
artefactos deben conservarse como baselines futuros y como evidencia de por que la nueva unidad
de analisis merece probarse.

## 10. Evidencia principal

- `START_HERE.md`: estado y capas L0-L4.
- `ESTADO.md`: segundo anotador como bloqueo y limites declarados.
- `Auditoria/tercera_generacion_2026_07_24/INFORME_TERCERA_GENERACION_2026_07_24.md`:
  cargos, limites y componentes que sobreviven.
- `Trabajo/minipiloto_actos_2026_07_25/CODEBOOK_ACTOS_V1.md`: ontologia y contradiccion C1.
- `Trabajo/minipiloto_actos_2026_07_25/ESQUEMA_RESULTADOS.md`: contrato de filas y log.
- `Trabajo/minipiloto_actos_2026_07_25/PLAN_ANALISIS_FIABILIDAD.md`: metricas y unidades.
- `Trabajo/minipiloto_actos_2026_07_25/CRITERIOS_GO_NO_GO.md`: puertas y decisiones.
- `Trabajo/minipiloto_actos_2026_07_25/scripts/analisis_minipiloto.py`: implementacion analitica.
- `Trabajo/minipiloto_actos_2026_07_25/tests/test_integracion_minipiloto.py`: cobertura sintetica.


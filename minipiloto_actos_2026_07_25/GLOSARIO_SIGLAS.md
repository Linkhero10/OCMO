# Glosario congelado de siglas e instituciones

**Sellado junto con el codebook. Es la única fuente de referencia autorizada durante la
anotación.** No consulte internet, ni un LLM, ni el documento original: si una sigla no está
aquí, anótela **tal como aparece en el texto** y déjelo dicho en `nota`. Que una sigla falte es
información útil sobre el instrumento, no un problema suyo.

---

## 1. Evaluación ambiental

| Sigla | Qué es | Qué hace |
|---|---|---|
| **SEA** | Servicio de Evaluación Ambiental | Administra el SEIA. Sus direcciones regionales y su dirección ejecutiva **resuelven** calificaciones ambientales |
| **SEIA** | Sistema de Evaluación de Impacto Ambiental | El procedimiento por el que pasan los proyectos |
| **RCA** | Resolución de Calificación Ambiental | El acto administrativo que **aprueba o rechaza** un proyecto. Es una `decision_institucional` |
| **EIA** | Estudio de Impacto Ambiental | La vía exigente de ingreso al SEIA |
| **DIA** | Declaración de Impacto Ambiental | La vía simplificada de ingreso |
| **ICE** | Informe Consolidado de Evaluación | Informe técnico previo a la RCA. Es `procedimiento_administrativo`, no decisión |
| **Adenda** | — | Respuesta del titular a observaciones durante la evaluación. `procedimiento_administrativo` |
| **PAC** | Participación Ciudadana | Instancia formal dentro del SEIA. Es `instancia_participativa` |
| **Comité de Ministros** | — | Órgano que **resuelve** reclamaciones administrativas contra una RCA. Sus resoluciones son `decision_institucional` |

## 2. Fiscalización y sanción

| Sigla | Qué es | Qué hace |
|---|---|---|
| **SMA** | Superintendencia del Medio Ambiente | Fiscaliza y sanciona el cumplimiento de las RCA |
| **Formulación de cargos** | — | Inicio del procedimiento sancionatorio. Es `procedimiento_administrativo` |
| **PDC** | Programa de Cumplimiento | Plan que presenta el infractor para subsanar. `procedimiento_administrativo` |
| **Resolución sancionatoria** | — | Multa, clausura o revocación. Es `decision_institucional` |
| **SISS** | Superintendencia de Servicios Sanitarios | Regula agua potable y aguas servidas |
| **SERNAGEOMIN** | Servicio Nacional de Geología y Minería | Fiscaliza seguridad minera |
| **DGA** | Dirección General de Aguas | Administra derechos de aprovechamiento de aguas |
| **CONAF** | Corporación Nacional Forestal | Administra áreas protegidas y bosque nativo |
| **DIRECTEMAR** | Dirección General del Territorio Marítimo | Fiscaliza el borde costero y la contaminación marina |

## 3. Sede judicial

| Sigla | Qué es | Nota |
|---|---|---|
| **Tribunal Ambiental** | Primero (Antofagasta), Segundo (Santiago), Tercero (Valdivia) | Sus sentencias son `decision_institucional`; los recursos que **recibe** son `accion_judicial` |
| **Reclamación (art. 17)** | Acción ante el Tribunal Ambiental contra un acto administrativo | `accion_judicial` cuando la presenta la parte |
| **Recurso de protección** | Acción constitucional ante Corte de Apelaciones | `accion_judicial` |
| **Corte Suprema** | — | Resuelve apelaciones y casaciones. Sus fallos son `decision_institucional` |
| **CDE** | Consejo de Defensa del Estado | Litiga por daño ambiental en representación del Estado |
| **Medida cautelar** | — | Es `decision_institucional` si la dicta el tribunal; `accion_judicial` si la solicita la parte |

## 4. Consulta indígena y territorio

| Sigla | Qué es |
|---|---|
| **Convenio 169 (OIT)** | Tratado que obliga a consultar a los pueblos indígenas ante medidas que les afecten |
| **Consulta indígena** | Instancia formal derivada del Convenio 169. Es `instancia_participativa` |
| **CONADI** | Corporación Nacional de Desarrollo Indígena |
| **ADI** | Área de Desarrollo Indígena |
| **Comunidad indígena / Asociación indígena** | Personas jurídicas de la Ley 19.253 |

## 5. Energía, minería y litio

| Sigla | Qué es |
|---|---|
| **CEOL** | Contrato Especial de Operación de Litio. Es `acuerdo_contractual` → clase `acto_de_mercado_o_corporativo` cuando se firma |
| **ENL** | Estrategia Nacional del Litio (política pública, 2023) |
| **CORFO** | Corporación de Fomento de la Producción. Titular de los contratos del Salar de Atacama |
| **SQM** | Sociedad Química y Minera de Chile |
| **CODELCO** | Corporación Nacional del Cobre (estatal) |
| **ENAP** | Empresa Nacional del Petróleo (estatal) |
| **CNE** | Comisión Nacional de Energía |
| **Coordinador Eléctrico Nacional** | Opera el sistema eléctrico |
| **SEN** | Sistema Eléctrico Nacional |
| **Descarbonización** | Plan de cierre de centrales a carbón |

## 6. Otras

| Sigla | Qué es |
|---|---|
| **SEREMI** | Secretaría Regional Ministerial. «El seremi de Medio Ambiente» es autoridad regional |
| **DS** | Decreto Supremo |
| **PDA** | Plan de Descontaminación Atmosférica |
| **PPDA** | Plan de Prevención y Descontaminación Atmosférica |
| **Zona saturada / latente** | Declaración administrativa sobre calidad del aire. `decision_institucional` |
| **Ley 21.546** | Ley que dispuso el cierre de la Fundición Ventanas (2023) |
| **Ley 19.300** | Ley de Bases Generales del Medio Ambiente |
| **Ley 20.417** | Crea el Ministerio del Medio Ambiente, la SMA y los Tribunales Ambientales |

---

## Si una sigla no está aquí

1. Anótela **literalmente** como aparece en el texto, en `actor_ejecutor` u `objeto_institucional`.
2. Marque `confianza = media` o `baja` según cuánto le impida decidir.
3. Escriba en `nota`: «sigla no está en el glosario: XXX».

**No la busque.** Ni en internet, ni en un LLM, ni preguntándole al otro anotador. La tasa de
siglas ausentes es un resultado del piloto y sirve para completar el glosario de la etapa 2.

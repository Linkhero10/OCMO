# Decisiones congeladas del mini-piloto

**Fecha:** 2026-07-25. **Estado:** cerradas. Modificar cualquiera de estas obliga a una versión
nueva del codebook y a **muestra nueva**; no se re-anota esta muestra con reglas cambiadas.

---

## 1. Muestra y esfuerzo

| # | Decisión |
|---|---|
| D1 | **30 documentos**: 10 Dominga, 10 Bocamina, 10 Quintero-Puchuncaví. No se reduce a 20 |
| D2 | Selección determinista por cobertura voraz de **diez ejes de dificultad**, semilla `20260725`. Los diez ejes están presentes en la muestra |
| D3 | Esfuerzo estimado **8–12 horas por anotador**; 246.825 caracteres por paquete, mediana 4.607 por documento |
| D4 | **Bloques de trabajo de 90 minutos como máximo**, con parada obligatoria al cumplirse |
| D5 | **Registro de tiempo por documento** obligatorio, en `REGISTRO_TIEMPOS_X.csv`, con número de bloque y observación |

## 2. Unidades y ontología del instrumento

| # | Decisión |
|---|---|
| D6 | Unidad de **observación** = documento. Unidad candidata de **análisis** = mención de acto. El **acto correferido se construye después** de la anotación |
| D7 | Un documento puede contener **cero, una o muchas** menciones. El caso cero se registra con `-M00` y `clase_de_acto = SIN_ACTO` |
| D8 | Toda mención exige **span textual literal**. Sin cita no hay mención |
| D9 | `estatus_realizativo`: **seis** valores cerrados |
| D10 | `clase_de_acto`: **nueve** valores cerrados, incluidos `INDECIDIBLE` y `SIN_ACTO` |
| D11 | Solo `realizado` y `retrospectivo` generan nodos de acto en el piloto |

## 3. Las tres reglas revisadas en esta versión

| # | Decisión |
|---|---|
| **D12** | **`retrospectivo` se define por la relación narrativa**, no por distancia en días: el documento presenta el acto como ocurrido **antes del episodio temporal principal que narra**. Los 60 días dejan de ser frontera ontológica |
| **D13** | `dias_acto_publicacion` es **variable descriptiva derivada**, calculada y nunca anotada. Los 60 días quedan como **bandera analítica** para detectar desacoples entre etiqueta narrativa y distancia temporal |
| **D14** | **Granularidad por cambio sustantivo**: se separan actos cuando cambia sustantivamente la **modalidad**, el **objetivo inmediato**, el **lugar**, el **actor ejecutor** o el **intervalo temporal**. Queda derogada la regla «un acto por día y organización convocante» |
| **D15** | **`ACTO_COMPUESTO`** (columna `acto_compuesto`, provisional): cuando una acción colectiva integra varias modalidades y el texto no permite separarlas inequívocamente. Se anota una mención y se listan las modalidades. Si supera el **15 %** de las menciones de acción colectiva, hay que rediseñar la granularidad en `v2` |
| **D16** | **`anunciado` es mención estructurada** que **no** genera nodo de acto realizado. Lleva `estado_ejecucion` (`ejecutado`/`abandonado`/`desconocido`) y `vinculo_ejecucion`. El vínculo anuncio→ejecución **no es correferencia** |

## 4. Métricas y puertas

| # | Decisión |
|---|---|
| D17 | **Ningún κ único global.** Cuatro componentes medidos por separado: detección, atributos, temporalidad, correferencia |
| D18 | Emparejamiento de menciones por **solapamiento de spans ≥1 carácter** (asignación máxima), con ≥50 % como análisis de sensibilidad |
| D19 | Puertas preinscritas, **no modificadas**: P1 F1 ≥ 0,75 · P2 α ≥ 0,67 · P3 α ≥ 0,67 · P4 fecha ±7 d ≥ 0,80 · P5 F1 retrospectividad ≥ 0,70 · P6 CoNLL F1 ≥ 0,65 |
| D20 | **Tres niveles de resultado**: **A** éxito · **B** zona intermedia que obliga a revisar el instrumento y repetir con muestra nueva · **C** condiciones terminales que cuestionan la unidad de acto |
| D21 | **G7**: ninguna media global compensa el fracaso de **`realizado`**, **`anunciado`**, **documentos sin nombre de proyecto (E5)** ni **conflictos territoriales difusos (E6)** |
| D22 | Ocho estratos de análisis de errores definidos **antes** de ver datos |

## 5. Prueba ontológica

| # | Decisión |
|---|---|
| D23 | Se buscan tríos `A~B`, `B~C`, `A≁C` bajo identidad contenciosa, con `≁` **declarado explícitamente**, no inferido de la ausencia de arista |
| D24 | **Un contraejemplo claro refuta la transitividad. No encontrar ninguno NO la demuestra**, y así debe reportarse. Se informa el número de tríos examinados |

## 6. Anotadores y cegamiento

| # | Decisión |
|---|---|
| D25 | **Los mismos dos anotadores** en el mini-piloto y en la etapa 2 |
| D26 | El acuerdo del mini-piloto es **diagnóstico** (sin entrenamiento previo); el de la etapa 2 es **post-entrenamiento**. Se declara así, no se trata como contaminación |
| D27 | El segundo anotador está ciego a: hipótesis específicas, resultados de HEBRA y FTD, arquitectura OCMO, respuestas esperadas y anotaciones del otro. **Sí conoce el tema general** |
| D28 | Rutas de salida separadas por anotador; identificadores ciegos distintos; orden de documentos distinto |
| D29 | **La sal y todos los mapas de cegamiento viven exclusivamente en `_local_no_versionar/`.** No se envían a ningún anotador ni se incorporan al repositorio |
| D30 | Prohibido el uso de LLM por parte de los anotadores para producir o revisar anotaciones |

## 7. Publicación

| # | Decisión |
|---|---|
| D31 | **El texto de prensa no se versiona.** El repositorio es público y son notas de terceros. Los paquetes completos se regeneran de forma determinista |
| D32 | Los hashes se calculan y verifican **sobre el blob de Git**, nunca sobre la copia de trabajo |
| D33 | `MUESTRA_MINIPILOTO.csv` no contiene identificadores de documento, títulos, fecha exacta ni dominio del medio |

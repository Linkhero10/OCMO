# Esquema de resultados del mini-piloto

Define la forma exacta de los datos que produce el experimento. Congelado junto con el codebook:
un cambio de esquema posterior a la anotación invalida la corrida.

---

## 1. Hoja de respuestas (`RESPUESTAS_ANOTADOR_X.csv`)

**Una fila por mención de acto.** Un documento produce 0..n menciones; el caso de 0 se registra
igualmente con `mencion_id` terminado en `-M00`.

| Campo | Tipo | Obligatorio | Valores admitidos |
|---|---|---|---|
| `uid_documento` | texto | sí | tal como aparece en el paquete del anotador |
| `mencion_id` | texto | sí | `<uid_documento>-M##`, correlativo por orden de aparición |
| `span_inicio` | entero | sí salvo `-M00` | offset de carácter sobre `texto_completo`, **inclusivo** |
| `span_fin` | entero | sí salvo `-M00` | offset de carácter, **exclusivo** |
| `span_textual` | texto | sí salvo `-M00` | cita literal del documento |
| `estatus_realizativo` | enum | sí salvo `-M00` | `realizado` · `anunciado` · `retrospectivo` · `proyectado_por_tercero` · `estado_o_consecuencia` · `discurso_sin_acto` |
| `clase_de_acto` | enum | sí | `decision_institucional` · `procedimiento_administrativo` · `accion_judicial` · `accion_colectiva` · `accion_discursiva_formal` · `acto_de_mercado_o_corporativo` · `instancia_participativa` · `INDECIDIBLE` · `SIN_ACTO` |
| `acto_compuesto` | enum | sí salvo `-M00` | `si` · `no` — ver codebook §3.1 |
| `modalidades` | texto | solo si `acto_compuesto = si` | modalidades nombradas por el texto, separadas por `;` |
| `actor_ejecutor` | texto | sí salvo `-M00` | literal del texto |
| `actor_destinatario` | texto | no | literal del texto; vacío si no consta |
| `objeto_institucional` | texto | no | expediente/RCA/causa/contrato **nombrado**; vacío si no consta |
| `objeto_territorial` | texto | no | sitio al nivel más fino nombrado |
| `fecha_acto` | fecha parcial | no | `AAAA-MM-DD` · `AAAA-MM` · `AAAA` · vacío |
| `precision_temporal` | enum | sí salvo `-M00` | `dia` · `mes` · `anio` · `desconocida` |
| `estado_ejecucion` | enum | solo si `estatus = anunciado` | `ejecutado` · `abandonado` · `desconocido` — ver codebook §2.1 |
| `vinculo_ejecucion` | texto | no | `mencion_id` del acto ejecutado, si está en el paquete. **No es correferencia** |
| `evidencia_textual` | texto | no | cita adicional que sostiene fecha, actor u objeto |
| `confianza` | enum | sí | `alta` · `media` · `baja` |
| `correferencia_con` | texto | no | `mencion_id` separados por `;`, simétrico |
| `nota` | texto | no | libre |

**Validaciones automáticas antes de analizar** (`scripts/validar_respuestas.py`):
1. Todo `uid_documento` pertenece al paquete de ese anotador; ningún uid ajeno.
2. Los 30 documentos aparecen al menos una vez (ninguno sin leer).
3. `mencion_id` único dentro del anotador y con el prefijo correcto.
4. Enums dentro de los valores admitidos.
5. `correferencia_con` apunta a `mencion_id` existentes del **mismo** anotador y es simétrico.
6. **Validación de offsets — la más importante, porque de ella depende que la métrica de
   detección exista.** Para cada fila con span:
   - `0 ≤ span_inicio < span_fin ≤ len(texto_completo)` (ambos dentro de rango);
   - `texto_completo[span_inicio:span_fin] == span_textual` **exactamente**, sin normalizar
     espacios ni mayúsculas;
   - `span_fin - span_inicio == len(span_textual)`;
   - **correspondencia inequívoca**: si `span_textual` aparece más de una vez en el documento,
     los offsets identifican **cuál** ocurrencia; se registra `ocurrencias_del_span` (calculado)
     para saber en cuántas filas la desambiguación fue necesaria.
   Una fila que falle cualquiera de estas se devuelve al anotador para corrección **antes** de
   calcular nada. No se descarta en silencio ni se "arregla" buscando la cadena.
7. Coherencia `fecha_acto` ↔ `precision_temporal`.
8. `modalidades` no vacío si y solo si `acto_compuesto = si`.
9. `estado_ejecucion` no vacío si y solo si `estatus_realizativo = anunciado`.
10. `vinculo_ejecucion` apunta a un `mencion_id` existente del mismo anotador y **no** aparece
    también en `correferencia_con` de la misma fila (son relaciones distintas).

**Variables derivadas, calculadas y nunca anotadas:**
`dias_acto_publicacion` = `fecha_publicacion` − `fecha_acto` (solo si `precision_temporal = dia`).
Es descriptiva: sirve para caracterizar la distribución y detectar casos donde la etiqueta
narrativa `retrospectivo` y la distancia temporal divergen. **No interviene en ninguna etiqueta.**

## 1.b Registro de tiempos (`REGISTRO_TIEMPOS_X.csv`)

Una fila por documento. Lo completa el anotador a medida que avanza.

| Campo | Valores |
|---|---|
| `uid_documento` | precargado |
| `bloque` | número de sesión de trabajo (máximo 90 minutos cada una) |
| `minutos` | tiempo dedicado a ese documento |
| `observacion` | libre; por ejemplo «texto muy largo», «tuve que releer tres veces» |

Sirve para dos cosas concretas: detectar **fatiga** —caída de menciones por documento en el
tramo final de un bloque— y detectar **casos anormalmente costosos**, que son candidatos a
revisión de codebook. El tiempo se reporta en el análisis, no se usa para descartar anotaciones.

---

## 2. Actos correferidos (derivado, no anotado)

Se construye **después** de la anotación, cerrando transitivamente `correferencia_con` dentro
de cada anotador por separado.

| Campo | Descripción |
|---|---|
| `acto_id` | `<anotador>-A###` |
| `menciones` | lista de `mencion_id` |
| `n_documentos` | documentos distintos que lo mencionan |
| `estatus_modal` | estatus más frecuente entre sus menciones; se registra si hay conflicto |
| `clase_modal` | ídem para clase |
| `fecha_consenso` | fecha más precisa disponible; se registra si hay conflicto |

**Advertencia registrada.** El cierre transitivo de la correferencia es una decisión de
construcción, no un dato: si el anotador marcó A~B y B~C, el acto resultante incluye A, B y C
aunque él nunca afirmara A~C. Se reporta cuántos actos se formaron por transitividad y no por
declaración directa.

**Prohibición explícita.** De estas cadenas **no se deriva** la pertenencia de actos distintos a
un mismo proceso contencioso. Correferencia e identidad procesual son relaciones de distinto
tipo y de distinto nivel (codebook §6.1); confundirlas produciría un artefacto del cierre
transitivo presentado como hallazgo. La pertenencia procesual se recoge con una pregunta
posterior y propia, y su análisis es **exploratorio**, no confirmatorio
(`PLAN_ANALISIS_FIABILIDAD.md` §5).

---

## 3. Log centrado en objetos (`PLANTILLA_LOG_OBJETOS.csv`)

**Construcción manual, después de la reconciliación.** Es el piloto representacional: comprobar
si la estructura puede levantarse **sin reglas específicas por caso**. No es un sistema, no
valida OCEL ni OCMO.

Una fila por par ⟨acto, objeto⟩ — un acto con cuatro objetos genera cuatro filas.

| Campo | Descripción |
|---|---|
| `acto_id` | del §2 |
| `fecha_acto` | fecha consensuada |
| `clase_de_acto` | clase consensuada |
| `estatus_realizativo` | estatus consensuado |
| `tipo_objeto` | `documento` · `proyecto` · `expediente` · `instalacion` · `territorio` · `actor` · `instrumento_institucional` · `proceso_contencioso_candidato` |
| `objeto_id` | identificador del objeto, estable dentro del piloto |
| `objeto_etiqueta` | nombre legible |
| `rol` | papel del objeto en el acto: `ejecutor` · `destinatario` · `objeto_en_disputa` · `sede` · `vehiculo` · `fuente` |
| `evidencia` | de qué mención sale el vínculo |
| `decision_ad_hoc` | **`si`/`no`** — marcar `si` cuando el vínculo exigió una regla específica de este caso |

**El campo `decision_ad_hoc` es el resultado del piloto representacional.** Si una fracción alta
de vínculos lo tiene en `si`, el log centrado en objetos no generaliza mejor que un diccionario
manual por caso, que es exactamente el defecto de HEBRA v2 que se quería superar.

---

## 4. Rutas y aislamiento

```
minipiloto_actos_2026_07_25/
├── CODEBOOK_ACTOS_V1.md            ← congelado por hash
├── MUESTRA_MINIPILOTO.csv          ← registro de la muestra (sin texto)
├── paquetes/                       ← versiones sin texto, para auditar el diseño
├── scripts/                        ← generación, validación y análisis
└── _local_no_versionar/            ← EXCLUIDO DE GIT
    ├── sal_cegamiento.json         ← sin esto no se reconstruye el mapa uid→documento
    ├── MAPA_CEGAMIENTO_PRIVADO.csv
    ├── PAQUETE_ANOTADOR_A.csv      ← con texto
    ├── PAQUETE_ANOTADOR_B.csv      ← con texto
    ├── anotador_A/                 ← solo A escribe aquí
    └── anotador_B/                 ← solo B escribe aquí
```

**Por qué el texto no se versiona.** El repositorio es público y los documentos son notas de
prensa de terceros. Los paquetes completos se regeneran de forma determinista desde el corpus
con `scripts/generar_paquetes.py`; en el repositorio quedan las versiones sin texto, que bastan
para auditar que no hay filtración de metadatos ni de respuestas.

**Por qué la sal vive fuera del repositorio.** Si la sal estuviera versionada, cualquiera podría
reconstruir el mapa `uid → documento` desde el script, y el cegamiento sería aparente. Es la
lección directa del episodio de `_arbitraje_mapping_PRIVADO.json`: un mapa de desanonimización
en un repositorio público deja de ser un secreto para siempre.

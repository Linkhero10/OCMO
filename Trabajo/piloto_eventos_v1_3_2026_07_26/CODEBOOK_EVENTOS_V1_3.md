# Codebook de eventos narrados v1.3

## Objetivo

Identificar pasajes que narran acciones, acontecimientos, estados o encuadres relevantes para
una controversia socioambiental. El documento puede contener cero, una o muchas menciones.

## Unidad

Una `mencion` es el tramo mínimo autosuficiente que permite identificar qué ocurrió o qué estado
se describe. Copie literalmente el tramo y entregue offsets de caracteres con inicio inclusivo y
fin exclusivo. `texto_completo[span_inicio:span_fin]` debe ser idéntico a `span_textual`.

## Tipo primario

Cada mención recibe exactamente un `tipo_mencion`.

| Valor | Regla operacional | Ejemplo |
|---|---|---|
| `acto_contencioso` | intervención atribuible que altera o intenta alterar la controversia | una comunidad presenta un recurso; la autoridad sanciona |
| `evento_del_mundo` | acontecimiento no necesariamente agentivo que cambia el contexto material | derrame, terremoto, episodio de contaminación |
| `estado_o_consecuencia` | condición o resultado persistente, no una nueva intervención | la planta permanece cerrada; la bahía sigue contaminada |
| `discurso_contexto` | opinión, diagnóstico, encuadre o antecedente agregado sin evento singular | un experto califica la zona como crítica |
| `INDECIDIBLE` | existe un tramo relevante, pero el texto no permite elegir responsablemente | agente o carácter del evento ambiguo |
| `SIN_EVENTO` | el documento no contiene ninguna mención relevante | única fila M00, sin span |

Las cuatro categorías sustantivas son mutuamente excluyentes. Si una oración contiene una
decisión y su consecuencia, cree dos menciones si cada una tiene un tramo identificable.

**Regla dura:** solo `acto_contencioso` recibe `clase_de_acto`. En todos los demás tipos,
`clase_de_acto` debe ser una cadena vacía.

## Clase de acto

Valores permitidos para `acto_contencioso`:

- `decision_institucional`
- `procedimiento_administrativo`
- `accion_judicial`
- `accion_colectiva`
- `accion_discursiva_formal`
- `acto_de_mercado_o_corporativo`
- `instancia_participativa`
- `otro_acto`
- `INDECIDIBLE`

## Temporalidad

`estatus_temporal` describe cómo el documento presenta la mención:

- `realizado`: ocurrió y es presentado como ocurrido;
- `anunciado`: se anuncia una acción futura, sin afirmar su ejecución;
- `retrospectivo`: se presenta como antecedente del episodio principal narrado;
- `proyectado`: un tercero anticipa, solicita o pronostica que ocurra;
- vacío: permitido para estados, contexto o casos sin estatus realizativo útil.

`fecha_evento` registra la fecha del evento, nunca automáticamente la publicación. Use
`precision_temporal`: `dia`, `mes`, `anio` o `desconocida`. Si es desconocida, la fecha queda
vacía. No consulte fuentes externas.

## Actores y objetos

Copie nombres explícitos o descripciones del texto. No complete por conocimiento previo.

- `actor_ejecutor`: quién realiza el acto o a quién se atribuye el evento;
- `actor_destinatario`: a quién se dirige;
- `objeto_institucional`: proyecto, expediente, contrato, instalación o procedimiento;
- `objeto_territorial`: lugar o unidad territorial directamente implicada.

## Correferencia

Dos menciones son correferentes solo si describen el mismo acontecimiento del mundo, no dos
eventos parecidos ni dos actos del mismo proceso. Exija compatibilidad de tipo, participantes,
objeto y tiempo. Declare los enlaces simétricamente. Un anuncio y su ejecución son eventos
distintos. Ante evidencia insuficiente, no enlace y explique la duda en `nota`.

## Documentos sin eventos

Entregue exactamente una fila con `mencion_id` terminado en `-M00`, `tipo_mencion=SIN_EVENTO`,
offsets y textos vacíos. No mezcle M00 con otras menciones del documento.

## Evidencia y confianza

`evidencia_textual` debe contener la cita mínima que respalda tipo, fecha y actores. Confianza:
`alta`, `media` o `baja`. La confianza no sustituye `INDECIDIBLE`.

## Prohibiciones

- No usar internet, buscadores, otras bases ni conocimiento externo.
- No inventar eventos ausentes.
- No fusionar menciones solo porque comparten proyecto o territorio.
- No inferir que un anuncio se ejecutó.
- No convertir fluidez narrativa en evidencia.

# Instrucciones para anotadores — mini-piloto de actos

Lea esto **completo** antes de abrir su paquete. Después lea el `CODEBOOK_ACTOS_V1.md`, también
completo. Solo entonces empiece.

---

## 1. Qué se le pide y qué NO

Se le pide leer 30 noticias e identificar, en cada una, **las menciones de actos contenciosos**
que contenga, con sus atributos. Puede haber ninguna, una o varias por noticia.

**No** se le pide resumir la noticia, ni decidir de qué conflicto trata, ni juzgar quién tiene
razón, ni evaluar ningún sistema informático.

**Lo que se está midiendo es si dos personas coinciden**, no si usted acierta. No hay respuesta
correcta publicada contra la cual se le compare. Anote lo que el codebook indica y, cuando el
codebook no alcance, use `confianza = baja` y escriba por qué en `nota`. **Esas notas son el
resultado más valioso del piloto.**

---

## 2. Reglas de aislamiento — no negociables

1. **No hable con el otro anotador** sobre los documentos, el codebook ni los criterios, hasta
   que ambos hayan entregado. Ni siquiera «me costó el número 7».
2. **No comparta archivos.** Su paquete y su hoja de respuestas viven solo en su carpeta.
3. **Prohibido el uso de LLM, sin excepciones.** No para producir anotaciones, no para
   revisarlas, no para sugerirlas, **y tampoco para consultar el significado de una sigla**.
   La única fuente de referencia autorizada es `GLOSARIO_SIGLAS.md`, que está congelado junto
   con el codebook.
4. **No busque en internet ni acceda al documento original.** Anote solo lo que el texto
   entregado dice. Si el texto está incompleto, esa es información sobre el corpus y debe
   registrarla en `nota`.
4.b **Si una sigla no está en el glosario**, anótela literalmente como aparece, baje su
   `confianza` y escríbalo en `nota`. La tasa de siglas ausentes es un resultado del piloto.
5. **No modifique el codebook.** Si encuentra un problema, anótelo en su bitácora y siga con la
   regla tal como está escrita. El codebook está congelado por hash.

---

## 3. Qué recibe

| Archivo | Qué es |
|---|---|
| `PAQUETE_ANOTADOR_X.csv` | Los 30 documentos: `uid_documento`, `orden`, `titulo`, `fecha_publicacion`, `medio`, `texto_completo` |
| `RESPUESTAS_ANOTADOR_X.csv` | Su hoja de respuestas, **vacía**. Una fila por **mención**, no por documento |
| `CODEBOOK_ACTOS_V1.md` | Las reglas |
| `REGISTRO_TIEMPOS_X.csv` | Precargado con sus 30 documentos; usted anota bloque y minutos |
| `BITACORA_ANOTADOR_X.md` | Texto libre: dudas, problemas, casos que el codebook no cubre |

## 3.b Qué NO recibe el segundo anotador, y por qué

Si usted es el segundo anotador, hay material del proyecto que **no** se le entrega, de forma
deliberada:

- Las **hipótesis específicas** del experimento y qué resultado favorecería a cuál.
- Los **resultados de HEBRA y de FTD**, los dos sistemas previos.
- La **arquitectura OCMO** y el papel que la capa de actos juega en ella.
- Cualquier **respuesta esperada** o ejemplo resuelto sobre estos 30 documentos.
- Las **anotaciones del otro participante**.

**Sí puede y debe conocer el tema general:** conflictos socioambientales de la transición
energética en Chile, y el hecho de que se está probando si dos personas coinciden al identificar
actos. Conocer el dominio mejora la anotación; conocer las hipótesis la sesga.

Los identificadores de documento de A y de B **son distintos y el orden también**. Es
deliberado, pero conviene ser preciso sobre qué protege y qué no: **ambos anotadores leen los
mismos 30 documentos** —esa es la definición de doble anotación— y los dos paquetes comparten
fecha de publicación y medio, de modo que dos personas que quisieran alinear sus paquetes
podrían hacerlo. Lo que los identificadores distintos impiden es la comparación **por
posición** y el intercambio descuidado de referencias («el número 7»). **El aislamiento real
depende de la regla 1 de §2, no del identificador.**

---

## 4. Procedimiento, en orden

### Pasada 1 — lectura sin anotar
Lea el documento completo una vez, sin escribir nada. Es para saber de qué trata antes de
segmentar.

### Pasada 2 — identificar menciones
Vuelva sobre el texto y marque cada tramo que refiera a un acto contencioso (§1 del codebook).
Para cada uno cree una fila con:

- `uid_documento`: tal como aparece en su paquete.
- `mencion_id`: `<uid_documento>-M01`, `-M02`, … en orden de aparición en el texto.
- `span_textual`: **cita literal, copiada y pegada**, del tramo mínimo que identifica el acto.
  No parafrasee. Si el acto se enuncia en dos partes distantes, use la más explícita y anote la
  otra en `evidencia_textual`.
- `span_inicio` y `span_fin`: **dónde está ese tramo** (ver §4.b).

### Pasada 2.b — los offsets, y por qué importan

`span_inicio` y `span_fin` son posiciones de carácter sobre `texto_completo`, con **inicio
inclusivo y fin exclusivo**. Deben cumplir exactamente:

```
texto_completo[span_inicio:span_fin] == span_textual
```

**Por qué se piden.** Sin ellos la métrica de acuerdo en detección no se puede calcular. Usted y
el otro anotador van a copiar frases distintas del mismo pasaje —una más corta, otra más
larga— y la única forma de saber que marcaron **lo mismo** es comparar posiciones. Buscar la
cadena en el texto no sirve: la misma frase puede aparecer varias veces.

**Cómo obtenerlos, sin herramientas raras.** Abra el `texto_completo` de la celda en un editor
que muestre la posición del cursor (Notepad++, VS Code, Sublime; en LibreOffice, `Ctrl+F` da la
posición). Coloque el cursor **justo antes** del primer carácter del span: ese número es
`span_inicio`. Colóquelo **justo después** del último carácter: ese es `span_fin`.

**Compruébelo usted mismo**: `span_fin − span_inicio` debe ser exactamente el número de
caracteres de `span_textual`. Si no coincide, hay un error de un carácter en alguno de los dos.

**Si el mismo texto aparece dos veces en el documento**, los offsets deciden cuál marcó. Marque
la ocurrencia que efectivamente sostiene la mención, no la primera que encuentre.

**Se validará automáticamente.** Una fila cuyos offsets no reproduzcan el span exacto se le
devolverá para corrección antes de calcular nada. No es un reproche: es la condición para que la
métrica exista.

**Si un documento no contiene ninguna mención, cree una fila con `mencion_id = <uid>-M00`,
`span_textual` vacío y `clase_de_acto = SIN_ACTO`.** No lo deje fuera: necesitamos saber que lo
leyó y decidió que no había nada.

### Pasada 3 — atributos
Complete, para cada mención: `estatus_realizativo`, `clase_de_acto`, `acto_compuesto`,
`modalidades`, `actor_ejecutor`, `actor_destinatario`, `objeto_institucional`,
`objeto_territorial`, `fecha_acto`, `precision_temporal`, `estado_ejecucion`,
`vinculo_ejecucion`, `evidencia_textual`, `confianza`.

Recuerde las cinco reglas que más se olvidan:
- La **fecha del acto no es la de publicación** (§5 del codebook).
- **`retrospectivo` se decide por la relación narrativa**, no por cuántos días hayan pasado:
  ¿es esto lo que el documento viene a contar, o el antecedente que necesita para contarlo?
  (§2.2).
- **`anunciado` nunca se convierte en realizado** por inferencia (§2 (a)); y lleva sus dos
  campos propios, `estado_ejecucion` y `vinculo_ejecucion` (§2.1).
- **Separe actos por cambio sustantivo** de modalidad, objetivo, lugar, ejecutor o intervalo; si
  una acción colectiva integra varias modalidades y el texto no permite separarlas, marque
  `acto_compuesto = si` en vez de inventar la separación (§3.1).
- Los actores se anotan **tal como los nombra el texto**, sin normalizar ni expandir siglas (§4).

### Pasada 4 — correferencia (no la salte)
Al terminar los 30 documentos, haga una **pasada dedicada** sobre su propia hoja buscando
menciones que refieran al mismo acto, **incluso entre documentos distintos**. Complete
`correferencia_con` con los `mencion_id` correspondientes, separados por `;`, y hágalo en
**ambas** filas.

Esta pasada es la parte del experimento que más fácilmente se omite y es una de las que se está
midiendo. Dedíquele tiempo explícito.

---

## 5. Bitácora

Vaya escribiendo en `BITACORA_ANOTADOR_X.md`, a medida que anota:

- Casos donde el codebook no le dio una respuesta clara.
- Reglas que le parecieron mal planteadas.
- Documentos donde el texto estaba truncado, era boilerplate o no permitía decidir.
- Cuánto tiempo le tomó cada bloque de 10 documentos.

No hace falta que sea prolijo. Hace falta que sea honesto.

---

## 6. Esfuerzo, bloques de trabajo y registro de tiempo

30 documentos, con longitudes muy dispares: la mediana es de unos 4.600 caracteres, pero hay
uno de más de 31.000. Estime **entre 8 y 12 horas** en total.

**Regla obligatoria: bloques de 90 minutos como máximo.** Al cumplirse los 90 minutos, pare,
aunque esté a mitad de un documento —anote hasta dónde llegó y retómelo en el bloque siguiente—.
La fatiga produce falsos negativos en la detección de menciones, que es justamente lo que se
está midiendo; un bloque largo contamina el resultado.

**Registre el tiempo por documento** en `REGISTRO_TIEMPOS_X.csv`, que viene precargado con sus
30 identificadores:

| Campo | Qué anotar |
|---|---|
| `bloque` | número de sesión: 1, 2, 3… |
| `minutos` | tiempo dedicado a ese documento |
| `observacion` | libre: «texto larguísimo», «tuve que releer», «no entendí el procedimiento» |

No es burocracia: sirve para detectar **fatiga** —si las menciones por documento caen al final
de cada bloque, el diseño de sesiones está mal— y **casos anormalmente costosos**, que son
candidatos a revisión del codebook. El tiempo se reporta; **nunca** se usa para descartar sus
anotaciones ni para evaluarle a usted.

---

## 7. Entrega

Guarde su hoja de respuestas y su bitácora **en su propia carpeta** y avise a quien coordina.
No las mueva a una ruta compartida. La reconciliación se hace después, en reunión, y recién
ahí verá las respuestas del otro anotador.

**Una vez entregado no modifique sus respuestas.** Si detecta un error después, anótelo en la
bitácora; se registrará como corrección posterior, no como anotación original.

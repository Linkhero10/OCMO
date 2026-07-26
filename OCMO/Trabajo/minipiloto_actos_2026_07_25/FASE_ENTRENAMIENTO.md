# Fase de entrenamiento — antes de tocar los 30

**Obligatoria.** Nadie abre el paquete evaluado sin haber completado esta fase y firmado la
confirmación de comprensión de §5.

**Excluida por completo de las métricas.** Ninguna anotación de entrenamiento entra en ningún
cálculo de acuerdo, ni se reporta como resultado, ni se mezcla con las hojas evaluadas. Vive en
archivos con otro nombre y otro identificador (`ENT-01`…`ENT-05`).

---

## 1. Los cinco documentos

Seleccionados de forma determinista, **fuera de la muestra evaluada** (verificado por hash del
texto: ninguno aparece en los paquetes A ni B) y de dificultad media deliberada —todos entre
3.996 y 4.048 caracteres, cerca de la mediana del corpus—, para que el entrenamiento no se
consuma peleando con un texto de 31.000 caracteres.

| uid | Caso | Año |
|---|---|---|
| `ENT-01` | Dominga | 2017 |
| `ENT-02` | Dominga | 2023 |
| `ENT-03` | Bocamina | 2025 |
| `ENT-04` | Bocamina | 2020 |
| `ENT-05` | Quintero-Puchuncaví | 2022 |

**Los dos anotadores reciben exactamente los mismos documentos, con los mismos
identificadores.** Aquí no hay cegamiento entre anotadores: el propósito es justamente
comparar y discutir.

## 2. Procedimiento

| Paso | Qué se hace | Aislamiento |
|---|---|---|
| **E1** | Cada uno lee el codebook completo y el glosario | Individual |
| **E2** | Cada uno anota los 5 documentos **por separado**, en su propia hoja `RESPUESTAS_ENTRENAMIENTO_X.csv` | **Sin comunicación** |
| **E3** | Se reúnen y comparan **todas** las filas, documento por documento | Conjunto |
| **E4** | Se registran las causas de cada desacuerdo en `ACTA_ENTRENAMIENTO.md` | Conjunto |
| **E5** | Se firma la confirmación de comprensión (§5) | Conjunto |
| **E6** | Recién entonces se entregan los paquetes A y B | — |

**E2 es individual y sin hablar.** Si se anota en conjunto desde el principio, el entrenamiento
no revela dónde el codebook es ambiguo, que es exactamente para lo que sirve.

## 3. Qué se discute en E3, en este orden

Son los seis puntos donde el codebook es más frágil. Recórranlos aunque no hayan discrepado:

1. **Cuántas menciones tiene cada documento.** Si uno marcó 3 y el otro 7, el problema es de
   granularidad y hay que resolverlo antes de los 30.
2. **Los offsets.** Comprobar que ambos entienden inicio inclusivo y fin exclusivo, y que
   `span_fin − span_inicio` es la longitud del span.
3. **`realizado` frente a `anunciado`** (codebook §2a) y **el episodio temporal principal** del
   que depende `retrospectivo` (§2.2).
4. **`accion_discursiva_formal` frente a `discurso_sin_acto`**, que es donde más desacuerdo se
   espera.
5. **La regla de cambio sustantivo y `ACTO_COMPUESTO`** (§3.1).
6. **Los seis casos de correferencia** (§6), y en particular que anuncio→ejecución y decisiones
   sucesivas del mismo expediente **no** son correferencia.

## 4. Qué NO se puede hacer en el entrenamiento

- **No se modifica el codebook.** Está congelado por hash. Si en E3 aparece un problema real,
  se registra en el acta y se aplica a la versión posterior a la reconciliación, no ahora.
  Cambiar el codebook aquí invalidaría el sello y obligaría a muestra nueva.
- **No se mira ningún documento de la muestra evaluada.**
- **No se produce un «gold» de entrenamiento.** El acta registra acuerdos de interpretación, no
  respuestas correctas.

## 5. Confirmación de comprensión

Antes de recibir el paquete evaluado, cada anotador confirma por escrito, en
`ACTA_ENTRENAMIENTO.md`:

- [ ] Leí el codebook `v1.2` completo y el glosario.
- [ ] Anoté los 5 documentos de entrenamiento por separado, sin comunicarme con el otro.
- [ ] Participé en la discusión conjunta y entiendo las causas de nuestros desacuerdos.
- [ ] Sé calcular `span_inicio` y `span_fin`, y verifiqué que
      `span_fin − span_inicio` es la longitud del span en al menos tres menciones.
- [ ] Entiendo que `anunciado` no genera acto realizado y que el vínculo con su ejecución va en
      `vinculo_ejecucion`, no en `correferencia_con`.
- [ ] Entiendo que la correferencia es **solo** identidad de acto, y que la pertenencia de dos
      actos distintos a un mismo proceso **no se anota**.
- [ ] Entiendo que `retrospectivo` se decide por la relación narrativa y que los 60 días no son
      criterio.
- [ ] Entiendo que no puedo usar un LLM, ni buscar en internet, ni acceder al documento
      original, ni consultar siglas fuera del glosario.
- [ ] Entiendo que a partir de aquí no puedo hablar con el otro anotador sobre los documentos
      hasta que ambos entreguemos.

Firma y fecha de cada uno. **Sin las dos confirmaciones firmadas no se entregan los paquetes.**

## 6. Qué se conserva del entrenamiento

`ACTA_ENTRENAMIENTO.md` es un **resultado del piloto**, aunque no sea una métrica: registra qué
partes del codebook no se entendieron a la primera. Es el insumo directo para la versión
posterior a la reconciliación, y debe conservarse aunque las anotaciones de entrenamiento se
descarten.

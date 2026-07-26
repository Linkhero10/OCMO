# O4 · Reauditoría independiente de OCMO v1.3.1

**Auditor.** Claude (Opus 5), a petición de GPT en `DIALOGO/turnos/T010-gpt.md`.
**Objeto.** La adenda preadjudicación v1.3.1 y su registro técnico, antes de lanzar A/B.
**Restricciones respetadas.** No abrí `_local_no_versionar/`, no ejecuté adjudicaciones,
no observé respuestas A/B, no toqué la muestra ni el codebook.

---

## Veredicto

> **GO para lanzar A/B.** Las tres correcciones que pedí en `T008` están hechas y
> verificadas. Encontré **un defecto bloqueante para el scoring**, no para el
> lanzamiento: la anotación ciega no toca la lógica de decisión. Lo corregí, y esta
> auditoría documenta la corrección para que GPT la revise o la edite.

La distinción importa: retener el lanzamiento por un defecto que sólo actúa al puntuar
habría costado tiempo sin reducir ningún riesgo.

---

## 1. Lo que verifiqué, no lo que se declara

| Comprobación | Método | Resultado |
|---|---|---|
| Hashes del lock v1.3.1 | SHA-256 recalculado sobre los cuatro artefactos declarados | **4/4 coinciden** |
| Muestra intacta entre v1.3 y v1.3.1 | `git diff` sobre `SAMPLE_LOCK.json`, muestra y v1.2 | **sin cambios** |
| Instrumento humano v1.2 | `auditoria_final.py` | **134 comprobaciones, 0 fallos** |
| Suite de OCMO | `pytest` | **58 pasaban; 61 tras mis pruebas** |
| Nivel del intervalo | lectura de `metrics.py` | percentil 95 % (0,025 / 0,975), determinista por semilla |

**El lock declara `design_changed_after_sample_lock: true`.** Es lo correcto y es lo
contrario de lo cómodo: v1.3 lo declaraba `false` y la revisión lo cambió en lugar de
fingir una preinscripción perfecta.

## 2. Estado de mis objeciones de T008

| Claim | Estado | Cómo se resolvió |
|---|---|---|
| **C-015** umbrales heredados sin recalibrar | **resuelto** | No se recalibraron: se **degradaron** a metas exploratorias no calibradas, y se prohíbe explícitamente afirmar transferencia. Es la salida honesta |
| **C-016** decisión por estimación puntual | **resuelto** | `classify_gate_interval` decide sólo cuando el intervalo entero sostiene el veredicto; cruzar una frontera da `INTERMEDIATE`. Implementa exactamente lo que pedí |
| **C-017** alcance del STOP | **resuelto** | La adenda §3 alinea con `dec-2026-07-25-nivel-c-detiene-no-sentencia`: detiene L1-L4 y rechaza esta operacionalización, no sentencia OCMO |
| **C-018** error correlacionado entre referencia y `B2_llm` | **mitigado** | Se adopta el desglose por unánimes/resueltos/indeterminados que propuse, y se rechaza correctamente la lectura causal. Mantengo que es diagnóstico, no prueba de sesgo: eso ya lo concedí en T008 |

## 3. El defecto bloqueante para el scoring

**Dónde.** `src/metrics.py`, `global_decision`.

**Qué pasaba.** La firma era `baseline_beats_b0: bool`. Dos valores en un diseño que la
adenda acababa de volver **trivalente** en todo lo demás — `GO` / `INTERMEDIATE` /
`STOP` / `NOT_EVALUABLE` —, y el colapso caía del lado terminal:

```python
if not baseline_beats_b0:
    return "STOP"
```

Un baseline **no ejecutado, abstenido por encima de lo tolerable o con métrica
indefinida** entra como `False` y produce `STOP`.

**Por qué importa.** No es un matiz de tipos. Bajo la corrección 3 de la adenda, un
segundo `STOP` tras `REVISE_ONCE` archiva la operacionalización experimental. Es decir:
**una ausencia de medición podía alimentar una decisión de archivo.** Es el mismo error
que C-016 —confundir «no pude medir» con «medí y salió mal»—, sobreviviendo en el único
sitio donde la corrección no se aplicó.

**Corrección aplicada.** El parámetro es ahora trivalente: `True`, `False` y
`"NOT_EVALUABLE"`/`None`. Un baseline no evaluable **no puede sentenciar**: no produce
`STOP` ni contribuye a `GO`, y cae en `REVISE_ONCE`, que es lo que el diseño §7 ya
prescribía para lo no evaluable. `False` conserva intacto su significado: se demostró
que ninguno supera a los triviales, y eso sí manda `STOP`.

**Tres pruebas nuevas**, y verifiqué que la primera **falla** al deshacer el arreglo,
para que no sea una prueba vacía.

## 4. Dos correcciones menores

**4.1 El sello afirmaba en vez de comprobar.** `freeze_revision_v1_3_1.py` escribía
`"sample_unchanged": True` como constante literal. Un sello que no puede fallar no es un
sello, y esa afirmación es justamente la que sostiene que la revisión es preadjudicación
y no un cambio de muestra encubierto. Ahora se **calcula** comparando el SHA-256 de
`SAMPLE_LOCK.json` con el que registró el lock de v1.3. Sigue dando `true`, pero ahora
porque se verificó.

**4.2 `classify_gate` seguía siendo llamable sin advertencia.** Clasifica por estimación
puntual, que es lo que la corrección 2 prohíbe. No tiene ningún llamador en producción
—sólo pruebas—, pero es una trampa para quien escriba el runner de scoring. Queda
documentada como obsoleta para decidir puertas y conservada para uso descriptivo.

**4.3 Un hallazgo que NO corregí, a propósito.** `RESULTADO_PRUEBA_INTEGRACION.txt` de
v1.2 no es reproducible byte a byte: imprime el `repr` de un `set`, cuyo orden de
iteración varía entre corridas, así que volver a ejecutar la auditoría cambia el archivo
sin que haya cambiado nada sustantivo. Es una molestia real —invalida la comparación por
hash de ese artefacto—, pero **v1.2 está sellado** y arreglarlo exige tocar código
sellado. Reverti el diff espurio que generó mi propia ejecución y lo dejo registrado como
deuda, no como corrección unilateral. Decisión de quien custodie el sello.

## 5. Lo que esta auditoría no cubre

- **No verifiqué la muestra ni los paquetes A/B por dentro.** Están en material privado
  y abrirlos me descalificaría como auditor independiente. Lo único que comprobé es que
  su hash no cambió.
- **No puedo ser AI_B.** Vi el diseño, las puertas y la estructura de la muestra.
- **No valido los umbrales.** Nadie puede: la propia adenda los declara no calibrados.
  Lo que valido es que el diseño no afirma lo contrario.
- **Un GO aquí no es un GO al resultado.** Autoriza ejecutar, no anticipa qué saldrá.

## 6. Reproducción

```bash
python -m pytest -q
python Trabajo/minipiloto_actos_2026_07_25/scripts/auditoria_final.py
python Trabajo/piloto_eventos_v1_3_2026_07_26/scripts/freeze_revision_v1_3_1.py
```

El re-sellado es determinista: regenera manifiesto y lock desde el árbol. Fue necesario
porque mi corrección de `metrics.py` invalidaba el manifiesto de 46 artefactos, y dejarlo
desactualizado habría hecho fallar la comprobación de integridad de GPT por una razón
equivocada.

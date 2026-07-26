# HEBRA / Fable 5 — mapa FARO

**FARO**: Flujo Auditable, Reproducible y Ordenado. Este archivo es la puerta de
entrada. Clasifica **todos** los artefactos de esta carpeta en fuentes, trabajo,
productos y sellados, con su estado epistémico, de modo que cualquiera pueda
seguir el paso a paso sin conocer el historial de la conversación.

Estados permitidos (`FARO.md`): Confirmado · Probable · Exploratorio · Ambiguo ·
No evaluable. Toda revisión hecha por IA se etiqueta
`expert_review_provisional_ai` y **nunca** se presenta como validación humana.

---

## 1. Por qué esta carpeta NO fue reordenada físicamente

**Decisión FARO registrada** (`dec-20260724-fable5-faro-orden-sin-mover-sellos`).

El orden se implementa como **capa de índice y linaje**, no moviendo archivos.
Razón, verificable:

| Obstáculo | Evidencia |
|---|---|
| 11 scripts usan rutas **absolutas** hardcodeadas | `grep -rl 'Path(r"D:\\Analisis'` sobre `*.py` |
| `hebra_v2_experimental/FROZEN.json` fija por hash **rutas relativas** (`src/subthread_dictionary.py`, `src/build_hierarchy.py`) | `verify_frozen.py` falla si cambian |
| `diagnostics_h0000/H0000_10_MANIFEST.json` fija 12 archivos por nombre en su carpeta | `build_hierarchy.py::verify_v1_untouched()` |

Mover carpetas rompería la verificación por hash y la reproducibilidad — es
decir, violaría las puertas **F** ("no modificar evidencia histórica") y **R**
("resultados reproducibles") del propio FARO. Un reordenamiento físico exige
refactorizar rutas absolutas, que es un cambio de código y queda fuera del
alcance congelado. Registrado como pendiente, no como omisión.

---

## 2. Fuentes (entrada; nunca se editan)

Ninguna vive en esta carpeta. Se consumen por ruta canónica:

| Fuente | Ruta |
|---|---|
| Corpus vigente (3.742 docs) | `01_bases_de_datos/03_refiltro_api_qwen_y_base_actual/06_base_actual_fusionada_3742_incluidas.csv` |
| Embeddings canónicos | `04_embeddings/01_embeddings_canonicos/active_corpus_embeddings_3742.npz` |

---

## 3. Trabajo (código y artefactos intermedios)

| Ruta | Qué es | Estado |
|---|---|---|
| `src/` | Pipeline HEBRA v1 (F0–F4): normalización de referentes, construcción de hilos, nulos, ablaciones | Confirmado |
| `outputs/` | Salidas generadas por `src/`. **No editar a mano** | Confirmado |
| `diagnostics_h0000/` | Diagnóstico estructural de H0000 (Fase 3B) + addenda correctivas | Confirmado · **sellado** (§5) |
| `hebra_v2_experimental/` | Arquitectura jerárquica macrohilo/subhilo, diccionario por macrohilo | Exploratorio · **congelado** (§5) |
| `hebra_v2_experimental/out_of_sample_benchmark/` | Aplicación del código congelado a 18 hilos ≠ H0000 | Confirmado (resultado negativo: cobertura 0 %) |
| `hebra_v3_experimental/` | Extractor general de objetos procesuales (sin reglas por hilo) | Exploratorio |
| `hebra_v3_experimental/blind_validation/` | Muestra ciega v3 (52 pares) + clave sellada + codebook | Confirmado · **sellado** (§5) |
| `h0000_validation_2026_07_22/` | Fases 1–4 de la validación empírica de H0000 | Confirmado |
| `cierre_metodologico_2026_07_23/` | Cierre metodológico: 2.ª adjudicación FTD, integración, ontología | Probable (ver §6) |
| `validacion/` | Adjudicación experta IA F4-B (240 ítems) | `expert_review_provisional_ai` |

---

## 4. Productos (informes legibles por terceros)

| Documento | Contenido |
|---|---|
| `FABLE5_INDEPENDENT_PROPOSAL_2026_07_22.md` | Propuesta independiente inicial |
| `F2_5_CHECKPOINT_2026_07_22.md`, `F2_6_LONG_TIER_DECISION_2026_07_22.md` | Decisiones de umbral y tier |
| `F4_REPORT_2026_07_22.md`, `V1_PERFORMANCE_FINAL_2026_07_22.md` | Rendimiento v1 |
| `FASE2_REPLICA_FABLE5_2026_07_22.md` + `FASE2_ADENDA_CORRECCIONES_2026_07_22.md` | Réplica cruzada y correcciones |
| `H0000_DIAGNOSTIC_REPORT_2026_07_22.md` + 2 addenda | Diagnóstico H0000 |
| `CROSS_REVIEW_FTD_2026_07_22.md` | Revisión cruzada de FTD |
| `entrega_hebra_para_revision/` | Paquete de entrega externa (adjudicaciones v3 de Claude y GPT) |
| `cierre_metodologico_2026_07_23/INFORME_CIERRE_METODOLOGICO_2026_07_23.md` | **Informe vigente de cierre**. Empezar aquí |

---

## 5. Sellados (no tocar; verificables por hash)

| Artefacto | Sello | Cómo verificar |
|---|---|---|
| `hebra_v2_experimental/src/*.py` | `FROZEN.json` | `python hebra_v2_experimental/src/verify_frozen.py` |
| `diagnostics_h0000/*` | `H0000_10_MANIFEST.json` + `H0000_11_EXPERIMENT_LOCK.json` | `verify_v1_untouched()` en `build_hierarchy.py` |
| `hebra_v3_experimental/blind_validation/V3B_BLIND_KEY_DO_NOT_OPEN.json` | `V3B_MANIFEST.json` | clave **ya desellada**: la muestra no sirve para una tercera adjudicación |
| `cierre_metodologico_2026_07_23/ftd_segunda_adjudicacion/*.json` | hash en el informe §2.1 | sellados antes del desciegue |

### 5.1 Cómo validar un hash correctamente (obligatorio en Windows)

**Los hashes de `FREEZE_MANIFEST.txt` y de los demás manifiestos están calculados sobre el
contenido almacenado en Git (con finales de línea LF), no sobre la copia de trabajo.** En
Windows, el checkout convierte los finales de línea a CRLF, de modo que el archivo en disco
tiene bytes distintos de los que se sellaron. `sha256sum` sobre esa copia devuelve un valor
que **no coincide**, y eso **no** significa que el sello se haya roto.

Forma correcta:

```bash
git show HEAD:ruta/al/archivo | sha256sum
```

Forma incorrecta en Windows (produce un falso positivo de alteración):

```bash
sha256sum ruta/al/archivo
```

Ejemplo real, sobre el único archivo cubierto por `FREEZE_MANIFEST.txt`:

| Cómo se calcula | SHA-256 | ¿Coincide con el manifiesto? |
|---|---|---|
| `git show HEAD:FABLE5_INDEPENDENT_PROPOSAL_2026_07_22.md \| sha256sum` | `3744458d…` | ✅ sí |
| `sha256sum FABLE5_INDEPENDENT_PROPOSAL_2026_07_22.md` (copia de trabajo, CRLF) | `6ea4710f…` | ❌ no — es el artefacto CRLF |

Para verificar el manifiesto completo desde el contenido de Git:

```bash
while read h f; do
  f="${f#\*}"
  printf '%s  %s\n' "$(git show "HEAD:$f" | sha256sum | cut -d' ' -f1)" "$f"
done < <(grep -E '^[0-9a-f]{64} ' FREEZE_MANIFEST.txt)
```

**Es el mismo fenómeno que el informe de cierre documentó en su §1.3** para la hoja ciega de
FTD: la copia publicada en GitHub difería de la canónica **solo** en la inserción de retornos
de carro, con similitud de secuencia 0,999. Un revisor externo que recalcule hashes sobre
archivos en disco concluirá erróneamente que la muestra fue alterada.

---

## 6. Estado epistémico de los hallazgos vigentes

Detalle y evidencia en `cierre_metodologico_2026_07_23/INFORME_CIERRE_METODOLOGICO_2026_07_23.md`.

| Hallazgo | Estado |
|---|---|
| H0000 es macroproceso válido; el nivel estricto es imperfecto | Probable |
| Nivel B de HEBRA v3 no detectaba fragmentación (defecto de instrumento) | Confirmado |
| Tasa de fragmentación reconstruida (24/24, 18/24) | **Ambiguo** — condicionada al 0,4–2 % de pares más similares |
| Señal de posible sobreabstención en FTD (15/20 y 18/20) | Probable — magnitud no cerrada; falta evaluación por documento |
| κ = 0,477 y acuerdo 75 % en el instrumento de FTD | Confirmado (cifras propias de ese instrumento) |
| Codebook de 4 categorías de FTD no representa el nivel intermedio | Probable |
| Complementariedad HEBRA–FTD | **No evaluable** — falta holdout |
| Extractor v3 generaliza (cobertura 98,8 % fuera de muestra) | Probable — pureza sin validar |

---

## 7. Reglas permanentes para esta carpeta

1. **No editar** `outputs/` a mano ni ningún artefacto de §5.
2. Toda corrida nueva registra: configuración, semilla, hashes y métricas.
3. Toda decisión va a `memory-bank/decisions.jsonl`; todo experimento a
   `memory-bank/experiments-log.jsonl`.
4. Distinguir siempre evidencia observada, cálculo determinista, inferencia,
   decisión teórica y recomendación.
5. Las revisiones por IA son `expert_review_provisional_ai`; no sustituyen
   validación humana ni permiten calcular acuerdo interhumano.
6. Ningún reemplazo de una pieza vigente sin cumplir el criterio de reemplazo
   de `FARO.md` (mismo universo, limitación medida, sin degradación crítica,
   estabilidad, reversión y decisión registrada).
7. **No usar subagentes** (regla de `AGENTS.md`), salvo instrucción explícita
   del usuario para un ejercicio concreto, que debe quedar registrada.

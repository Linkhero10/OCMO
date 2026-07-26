# Linaje de artefactos — HEBRA / Fable 5

Qué deriva de qué, en orden de dependencia. Permite reconstruir el paso a paso
sin conocer el historial de la conversación. Complementa `README.md` (mapa FARO).

## Cadena principal

```
corpus 3.742 (01_bases_de_datos/…/06_base_actual_fusionada_3742_incluidas.csv)
  └─ src/f1_normalize_referents.py          → outputs/f1_referents.csv          [v1, histórico]
  └─ src/f1_5_normalize_referents_v2.py     → outputs/f1v2_referents.csv        [VIGENTE]
       └─ src/f2_build_threads.py           → outputs/f2b_idf_v2_L2_threads.csv
                                            → outputs/f2b_idf_v2_L2_edges.csv
            └─ diagnostics_h0000/h0000_diagnostics.py
                 → H0000_01…07 (subgrafo, métricas, topología, particiones, poda)
                 → H0000_08_BLIND_REVIEW_SHEET.json      (104 pares)
                 → H0000_09_BLIND_KEY_DO_NOT_OPEN.json   (clave, ya desellada)
                 → H0000_10_MANIFEST.json / H0000_11_EXPERIMENT_LOCK.json
            └─ diagnostics_h0000/h0000_addendum.py
                 → H0000_12…16 (addenda correctivas)
```

## Rama de validación de H0000

```
H0000_08_BLIND_REVIEW_SHEET.json
  ├─ adjudicación GPT-5.6      → PAQUETE_VALIDACION…/RESPUESTA_HEBRA_GPT_5_6_2026_07_22.json
  ├─ adjudicación Claude       → PAQUETE_VALIDACION…/RESPUESTA_HEBRA_CLAUDE_SONNET_5_2026_07_22.json
  └─ adjudicación Gemini       → conservada como artefacto histórico, NO usada como voto
       └─ h0000_validation_2026_07_22/fase1_2_integrate.py  (+ clave sellada)
            → H0000_VALIDATION_INTEGRATED_2026_07_22.json
            → fase2_stratum.py  → H0000_VALIDATION_BY_STRATUM_2026_07_22.csv
            → fase3_adjudicate_disagreements.py → H0000_DISAGREEMENTS_ADJUDICATED_2026_07_22.json
            → fase4_structural_diagnosis.py → _fase4_structural_evidence.json
                 → H0000_FINAL_EMPIRICAL_REPORT_2026_07_22.md
                 → HEBRA_HIERARCHICAL_DESIGN_2026_07_22.md
```

## Rama v2 (diccionario por macrohilo) — congelada

```
HEBRA_HIERARCHICAL_DESIGN_2026_07_22.md
  └─ hebra_v2_experimental/src/subthread_dictionary.py   ┐ sellados por FROZEN.json
  └─ hebra_v2_experimental/src/build_hierarchy.py        ┘
       → artifacts/node_subhilo_assignment.csv, bridge_crossings.csv,
         subhilo_purity_coverage.json, HIERARCHY_MANIFEST.json
       └─ out_of_sample_benchmark/src/prepare_thread_inputs.py + run_benchmark.py
            → artifacts/out_of_sample_summary.json   [resultado negativo: cobertura 0 % en 18 hilos]
       └─ out_of_sample_benchmark/src/compare_with_ftd_skeleton.py   [escrito, NO ejecutado como veredicto]
```

## Rama v3 (extractor general) — exploratoria

```
corpus 3.742 (columnas llm_*/geo_*, extraídas una sola vez para todo el corpus)
  └─ hebra_v3_experimental/src/general_extractor.py     (reusa base_key() de f1_5 por importación)
       └─ src/build_general_subthreads.py
            └─ src/run_v3_validation.py
                 → artifacts/v3_validation_summary.json
                 → artifacts/v3_node_assignment_all_threads.csv
                      └─ blind_validation/build_blind_sample_v3.py   (semilla 20260781)
                           → V3B_BLIND_REVIEW_SHEET.json   (52 pares)
                           → V3B_BLIND_KEY_DO_NOT_OPEN.json
                           → V3B_MANIFEST.json
                           → PROMPT_V3B_ADJUDICACION_2026_07_23.md
                                └─ entrega_hebra_para_revision/V3B_CLAUDE_ADJUDICACION…json
                                └─ entrega_hebra_para_revision/V3B_GPT56_ADJUDICACION…json
```

## Rama de cierre metodológico (cruza HEBRA y FTD)

```
V3B_* (adjudicaciones Claude + GPT) + V3B_BLIND_KEY
  └─ cierre_metodologico_2026_07_23/scripts/crosscheck.py
       └─ reconstruct_nivel_b.py   → reconstrucción determinista del Nivel B
            └─ fase4_fase5_analysis.py   → desglose por macrohilo + insumos de ontología

FTD: gpt5.6sol/outputs/human_review_blind.csv  (sha256 3eae0f81…)
  └─ [despojada de source_id/target_id] → ftd_segunda_adjudicacion/FTD_BLIND_SHEET_STRIPPED_60.csv
       └─ 2.ª adjudicación (subagente aislado)  → FTD_SEGUNDA_ADJUDICACION_CLAUDE…json  (sellada, sha256 eac01445…)
            └─ scripts/fase3_integracion.py  (+ clave FTD + 1.ª adjudicación GPT-5.6)
                 → FTD_INTEGRACION_DOS_ADJUDICACIONES.csv
                 → FTD_DESACUERDOS_CLASIFICADOS.csv   [clasificación circular, RETIRADA]
                      └─ ARBITRAJE_15_DESACUERDOS_ANONIMO.csv   (X/Y anonimizado, orden aleatorizado)
                           → FTD_ARBITRAJE_TERCERO_2026_07_24.json   [cegamiento INCOMPLETO]
                                → INFORME_CIERRE_METODOLOGICO_2026_07_23.md
```

## Artefactos deliberadamente NO usados

| Artefacto | Motivo |
|---|---|
| `RESPUESTA_HEBRA_GEMINI_2026_07_22.json` | Inconsistencias entre justificaciones y textos; conservado como histórico, excluido como voto |
| `outputs/f1_referents.csv` (v1) | Sustituido por `f1v2_referents.csv`; v1 fundía relaciones como si fueran sinónimos |
| `FTD_DESACUERDOS_CLASIFICADOS.csv` (columna `clasificacion`) | Clasificación circular retirada; sustituida por el arbitraje |
| `compare_with_ftd_skeleton.py` | Escrito pero no ejecutado como veredicto: falta decidir la unidad de análisis común |

## Puntos de ruptura conocidos

1. **Rutas absolutas** en 11 scripts: impiden mover carpetas sin refactor.
2. **Clave V3B ya desellada**: los 52 pares no sirven para una tercera adjudicación ciega.
3. **Clave FTD publicada** en su propio repositorio: los 60 pares tampoco.
4. **Material FTD truncado a 1.000 caracteres** frente a 6.000 en HEBRA: impide
   comparar directamente la calidad de adjudicación entre ambos instrumentos.

# Auditoría — HEBRA

La cadena de evidencia completa, en orden cronológico. Es la zona más importante
del proyecto: **HEBRA vale hoy por lo que documentó, no por lo que agrupó.**

| Carpeta | Qué contiene | Estado |
|---|---|---|
| `diagnosticos_h0000/` | 12 artefactos sellados del grafo H0000 + addenda (puentes, satélites, heterogeneidad, DSU vs comunidad, grilla Leiden-CPM) + lock del experimento | Sellado, no recalcular |
| `validacion_ciega_h0000/` | 104 pares adjudicados a ciegas por dos modelos; diseño jerárquico v2 | `expert_review_provisional_ai` |
| `adjudicacion_experta/` | Manifiesto y método de la adjudicación experta por IA | `expert_review_provisional_ai` |
| `outputs_v1/` | 65 artefactos de corrida de v1: cobertura de referentes, notas metodológicas, sellos F4 | Evidencia de corrida |
| `cierre_metodologico_2026_07_23/` | **El informe conjunto HEBRA + FTD**, con dos rondas de corrección tras revisión externa | `Confirmado` |
| `informes/` | Informes de fase (H0000, F2.5, F2.6, F4, FASE2, V1) + `README_faro_legacy.md` y `LINAJE_legacy.md`, que son el mapa FARO anterior a esta migración | Histórico |
| `sellos/` | `FREEZE_MANIFEST.txt` y el archivo que protege | Sellado |

## Cómo verificar un sello

Sobre el **blob de Git**, nunca sobre la copia de trabajo:

```bash
git show HEAD:HEBRA/Auditoria/sellos/FABLE5_INDEPENDENT_PROPOSAL_2026_07_22.md | sha256sum
```

En Windows el checkout convierte los finales de línea a CRLF y `sha256sum` sobre
el archivo en disco devuelve otro valor. **Eso no indica alteración.**

## Nota sobre el cierre metodológico

Audita HEBRA **y** FTD. FTD vive en otro repositorio
(`Linkhero10/gpt5.6sol-ftd-core`); aquí está la copia que se usó como evidencia.
Su §11 registra las correcciones aceptadas tras revisión externa, en lugar de
editarlas en silencio.

## Retirado del árbol de trabajo

`cierre_metodologico_2026_07_23/ftd_segunda_adjudicacion/_arbitraje_mapping_PRIVADO.json`
se retiró de la rama el 2026-07-25 sin reescribir la historia. Justificación en
`NOTA_RETIRADA_MAPPING.md`, en esa misma carpeta.

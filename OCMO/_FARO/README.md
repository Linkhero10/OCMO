# _FARO — OCMO

Infraestructura, no contenido. Nada de lo que hay aquí es un resultado del
proyecto: es lo que permite navegarlo y auditarlo.

| Ruta | Qué es |
|---|---|
| `project.yaml` | Declaración del proyecto: tipo, zonas, perfiles, skills |
| `memory-bank/active-context.md` | Estado vigente en una pantalla |
| `memory-bank/decisions.jsonl` | **Toda decisión con su justificación y sus artefactos afectados** |
| `memory-bank/next-actions.md` | Lo siguiente, en orden, con su bloqueo |
| `memory-bank/current-handoff.md` | Traspaso a una sesión nueva o a otra IA |
| `repo_index/artifact_map.yaml` | Ruta canónica de cada artefacto |
| `repo_index/pipeline_dag.yaml` | Qué depende de qué |
| `propuestas/skills/` | Capacidades locales candidatas a promoción global |

Las skills globales **no se copian**: se referencian desde `project.yaml`.

# Start Here — HEBRA

**Qué es.** HEBRA es la primera propuesta metodológica del proyecto para reconstruir
procesos socioambientales a partir de prensa: un **árbol de dos niveles** sobre
documentos —macrohilo (componente conexo de un grafo de similitud) y subhilo
(clase de equivalencia de un nombre de proyecto)—.

**Estado: SUSPENDIDO — superado conceptualmente.** No está abandonado ni borrado:
su evidencia sostiene las conclusiones de la tercera generación y varias de sus
piezas sobreviven dentro de OCMO. Antes de tocar nada, leer `ESTADO.md`.

## Apertura austera

1. Leer este archivo.
2. Leer `ESTADO.md` — qué está completo, qué falta, qué está bloqueado y por qué.
3. Leer `_FARO/memory-bank/active-context.md`.
4. Consultar `_FARO/repo_index/artifact_map.yaml` para ir al artefacto exacto.
5. Solo entonces abrir archivos de `Auditoria/`.

No leer `Auditoria/outputs_v1/` completo: son 65 artefactos de corrida. Ir por el
mapa de artefactos.

## Las cinco zonas

| Zona | Qué contiene aquí |
|---|---|
| `Fuentes/` | Punteros a lo externo. **El corpus no se versiona**: ver `Fuentes/README.md` |
| `Trabajo/` | El código: `src_v1/`, `hebra_v2/`, `hebra_v3/` |
| `Productos/` | `entrega_para_revision/` — el paquete que se entregó a revisión externa |
| `Auditoria/` | Diagnósticos sellados, validaciones ciegas, adjudicaciones, informes de fase y el cierre metodológico conjunto con FTD |
| `_FARO/` | Memoria, decisiones, índices de artefactos y DAG. Infraestructura, no contenido |

## Las tres versiones, en una frase cada una

| Versión | Qué hace | Estado |
|---|---|---|
| **v1** | Macrohilo = componente conexo del grafo de similitud con umbral congelado | `Confirmado` como implementación; **refutado** como definición de proceso |
| **v2** | Subhilo = clave canónica de un diccionario regex escrito a mano para H0000 | `Confirmado`; **0 % de cobertura fuera de muestra**, por diseño |
| **v3** | Subhilo = `base_key(llm_project_name)`, sin diccionario | `Confirmado`; refutado por no-monotonía de la identidad por nombre |

## Qué sobrevive de HEBRA

Está en `ESTADO.md` §3 con su justificación. En corto: **el aparato epistémico,
no el modelo**. Trazabilidad por asignación, abstención explícita como esquema,
la negativa a coronar un algoritmo comunitario, la negativa a fusionar puentes en
silencio, la multipertenencia de v2 y el benchmark que reportó su propio fracaso.

## Relación con OCMO

`OCMO/` es el proyecto sucesor. No es una versión de HEBRA: cambia la unidad de
análisis. La cadena de razonamiento que lleva de uno a otro está en
`OCMO/Auditoria/tercera_generacion_2026_07_24/`.

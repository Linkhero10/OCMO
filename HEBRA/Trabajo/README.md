# Trabajo — HEBRA

El código y los módulos del dominio. Tres versiones, ninguna en desarrollo activo.

| Módulo | Qué es | Estado FARO | Sello |
|---|---|---|---|
| `src_v1/` | Pipeline v1: normalización de referentes, construcción de grafo, umbral | `Confirmado` | Congelado por `../Auditoria/diagnosticos_h0000/H0000_11_EXPERIMENT_LOCK.json` |
| `hebra_v2/` | Jerarquía macrohilo/subhilo con `subthread_dictionary.py` (regex por macrohilo) | `Confirmado` | `hebra_v2/FROZEN.json` fija por hash `src/subthread_dictionary.py` y `src/build_hierarchy.py` |
| `hebra_v3/` | Extractor general: subhilo = `base_key(llm_project_name)`, sin diccionario | `Confirmado` | Sin sello propio; validado fuera de muestra |

## Qué NO hacer

- No recalcular el grafo ni el umbral de v1: rompe la verificación por hash de la
  evidencia sellada.
- No «arreglar» el diccionario de v2: su 0 % de cobertura fuera de muestra es un
  resultado, no un defecto.
- No ampliar v3 con más reglas de normalización: el problema es de definición, no
  de umbral. Ver `../ESTADO.md` §4.

## Dependencia crítica declarada

v3 depende enteramente de las columnas `llm_*` del corpus, **cuya calidad nunca se
auditó**. El propio diseño lo declara en `hebra_v3/GENERAL_EXTRACTOR_DESIGN_2026_07_23.md` §5.

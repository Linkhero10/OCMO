# FARO — HEBRA

**FARO** significa **Flujo Auditable, Reproducible y Ordenado**. Este archivo no
reemplaza el protocolo: lo instancia para HEBRA. El protocolo general vive en
`D:\FARO_GLOBAL\FARO.md` y el del proyecto matriz en
`01_proyecto_universidad\FARO.md`.

## Regla central

Ninguna afirmación de este proyecto es válida sin: fuente · artefacto exacto ·
criterio de evaluación · evidencia · decisión · riesgo residual · verificación
reproducible.

## Puertas, instanciadas para HEBRA

### F — Fuente y frontera
- El corpus de 3.742 noticias es **fuente externa**: no vive aquí y no se versiona.
- El grafo y los umbrales de v1 están **congelados**: `Auditoria/diagnosticos_h0000/`
  no se recalcula ni se modifica.
- `Auditoria/sellos/FREEZE_MANIFEST.txt` protege un artefacto por hash.

### A — Auditoría y alternativas
- Toda cifra de HEBRA se contrasta contra la adjudicación ciega correspondiente.
- Los resultados negativos (benchmark fuera de muestra al 0 %) se conservan como
  evidencia, no se ocultan.

### R — Resultados reproducibles
- Cada salida vive en `Auditoria/outputs_v1/` con su manifiesto.
- `Trabajo/hebra_v2/FROZEN.json` fija por hash los módulos de v2.

### O — Orden y cierre
- Las decisiones están en `_FARO/memory-bank/decisions.jsonl`.
- El estado vigente y lo que falta están en `ESTADO.md`.
- **HEBRA está SUSPENDIDO**: ver `ESTADO.md` §1 antes de reanudar nada.

## Estados permitidos

`Confirmado` · `Probable` · `Exploratorio` · `Ambiguo` · `No evaluable`.

Toda revisión hecha por IA se etiqueta `expert_review_provisional_ai` y **nunca**
se presenta como validación humana independiente.

## Convención epistémica de los documentos

Heredada del informe de cierre y usada en todo el proyecto:
**[EV]** evidencia observada · **[CD]** cálculo determinista reproducible ·
**[INF]** inferencia · **[DT]** decisión teórica · **[REC]** recomendación.

# FARO — OCMO

**FARO** significa **Flujo Auditable, Reproducible y Ordenado**. Este archivo no
reemplaza el protocolo: lo instancia para OCMO. El protocolo general vive en
`D:\FARO_GLOBAL\FARO.md` y el del proyecto matriz en
`01_proyecto_universidad\FARO.md`.

## Regla central

Ninguna afirmación de este proyecto es válida sin: fuente · artefacto exacto ·
criterio de evaluación · evidencia · decisión · riesgo residual · verificación
reproducible.

## Puertas, instanciadas para OCMO

### F — Fuente y frontera
- El corpus de 3.742 noticias es **fuente externa** y no se versiona aquí.
- El texto de prensa **nunca** entra al repositorio: es material de terceros y el
  repositorio es público. Los paquetes se regeneran de forma determinista.
- La sal y los mapas de cegamiento viven **solo** en `_local_no_versionar/`.

### A — Auditoría y alternativas
- Ningún acuerdo IA–IA cuenta como fiabilidad: el mismo tipo de modelo extrajo
  los atributos que se juzgarían.
- Toda métrica se preinscribe antes de ver datos. Un análisis no preinscrito se
  etiqueta explícitamente como exploratorio.

### R — Resultados reproducibles
- Los hashes se calculan y verifican **sobre el blob de Git**, nunca sobre la
  copia de trabajo (en Windows el checkout convierte a CRLF).
- `Trabajo/minipiloto_actos_2026_07_25/scripts/auditoria_final.py` debe devolver 0.

### O — Orden y cierre
- Las decisiones congeladas están en
  `Trabajo/minipiloto_actos_2026_07_25/DECISIONES_CONGELADAS.md` (33 decisiones).
- **OCMO no ha ejecutado ninguna anotación humana.** Ver `ESTADO.md` §2.

## Estados permitidos

`Confirmado` · `Probable` · `Exploratorio` · `Ambiguo` · `No evaluable`.

Toda revisión hecha por IA se etiqueta `expert_review_provisional_ai` y **nunca**
se presenta como validación humana independiente.

## Convención epistémica de los documentos

Heredada del informe de cierre y usada en todo el proyecto:
**[EV]** evidencia observada · **[CD]** cálculo determinista reproducible ·
**[INF]** inferencia · **[DT]** decisión teórica · **[REC]** recomendación.

# Estado de OCMO

**Fecha:** 2026-07-26. Responde: **qué está completo, qué falta, qué bloquea.**

---

## 1. Estado global: v1.2 histórica; v1.3.1 corregida, no adjudicada

El instrumento v1.2 permanece terminado, auditado y sellado por hash. Una auditoría
independiente posterior detectó una contradicción acto/no-acto y una alineación de
IDs no implementada de extremo a extremo. No debe ejecutarse sin revisión.

Felipe aprobó v1.3: unidad `evento_narrado`, referencia IA-first y revisión humana
posterior. Una auditoría preadjudicación produjo v1.3.1: decisión por intervalo,
alcance no sentencioso de STOP, abstención automática tipada y diagnóstico por
origen de referencia. La muestra, el codebook y los paquetes A/B permanecen
idénticos. **No se ha producido ninguna adjudicación ni resultado v1.3.**

Verificable en cualquier momento:

```bash
python OCMO/Trabajo/minipiloto_actos_2026_07_25/scripts/auditoria_final.py
```

Devuelve 0 solo si las 134 comprobaciones pasan, incluida la ejecución de la
prueba de integración.

## 2. Qué está completo

| Componente | Estado FARO | Dónde |
|---|---|---|
| Revisión adversarial de HEBRA y FTD (7 subagentes) | `Confirmado` | `Auditoria/tercera_generacion_2026_07_24/subagentes/` |
| Evidencia empírica propia sobre el corpus | `Confirmado` | `Auditoria/tercera_generacion_2026_07_24/DESCRIPTIVOS_CORPUS_3742.md` |
| Informe consolidado con correcciones integradas | `Confirmado` | `Productos/informe_consolidado/` |
| Registro de correcciones tras auditoría externa | `Confirmado` | `Auditoria/tercera_generacion_2026_07_24/ADENDA_CORRECCIONES_2026_07_25.md` |
| Codebook de actos **v1.2**, sellado | `Confirmado` | `Trabajo/minipiloto_actos_2026_07_25/CODEBOOK_ACTOS_V1.md` |
| Muestra de 30 documentos, 10 ejes de dificultad | `Confirmado` | `Trabajo/.../MUESTRA_MINIPILOTO.csv` |
| Paquetes ciegos A y B, mismos 30 documentos | `Confirmado` — 30/30 texto idéntico por SHA-256 | `Trabajo/.../paquetes/` |
| Fase de entrenamiento, 5 documentos fuera de muestra | `Confirmado` | `Trabajo/.../FASE_ENTRENAMIENTO.md` |
| Glosario de siglas congelado | `Confirmado` | `Trabajo/.../GLOSARIO_SIGLAS.md` |
| Plan de análisis y criterios go/no-go preinscritos | `Confirmado` | `Trabajo/.../PLAN_ANALISIS_FIABILIDAD.md`, `CRITERIOS_GO_NO_GO.md` |
| Implementación del análisis (7 componentes) | `Confirmado` | `Trabajo/.../scripts/analisis_minipiloto.py` |
| Prueba de integración de extremo a extremo | `Confirmado` — 59 comprobaciones, 0 fallos | `Trabajo/.../tests/` |
| Auditoría determinista | `Confirmado` — 134 comprobaciones, 0 fallos | `Trabajo/.../scripts/auditoria_final.py` |
| Auditoría independiente GPT | `Confirmado` | `Auditoria/auditoria_independiente_gpt_2026_07_26/` |
| Auditoría bibliográfica 2024-2025 | `Confirmado` | `Auditoria/literatura_eventos_ocmo_2026_07_26/` |
| Diseño v1.3 IA-first | `Aprobado e implementado` | `_FARO/designs/OCMO_V1_3_PILOTO_RAPIDO_DISENO_2026_07_26.md` |
| Muestra v1.3, 15 documentos nuevos | `Sellada` | `Trabajo/piloto_eventos_v1_3_2026_07_26/SAMPLE_LOCK.json` |
| Contratos, integración, métricas y baselines | `Implementado; no ejecutado sobre referencia real` | `Trabajo/piloto_eventos_v1_3_2026_07_26/` |
| Entregas ciegas A/B | `Preparadas localmente; no versionadas` | `Trabajo/piloto_eventos_v1_3_2026_07_26/_local_no_versionar/ENTREGA_AI_*/` |
| Adenda y lock v1.3.1 | `Sellados antes de adjudicación` | `_FARO/designs/OCMO_V1_3_1_ADDENDUM_PRE_ADJUDICACION_2026_07_26.md`, `Trabajo/.../EXPERIMENT_LOCK_V1_3_1.json` |

## 3. Qué falta para v1.3

| Falta | Estado FARO | Depende de |
|---|---|---|
| Revisión formal del archivo de diseño | `Completa` | aprobación de Felipe, 2026-07-26 |
| Implementación TDD v1.3 | `Completa` | pruebas sintéticas |
| Muestra nueva de 15 documentos | `Sellada` | `SAMPLE_LOCK.json` |
| Paquetes y prompts ciegos A/B | `Listos` | entrega a tareas externas |
| Paquete R | `Bloqueado correctamente` | respuestas A/B y discrepancias reales |
| Adjudicaciones IA A/B/R | `No ejecutadas` | Paquetes sellados |
| Referencia provisional multi-IA | `No evaluable` | Adjudicaciones |
| Baselines B0/B1/B2 | `No ejecutados` | Referencia sellada |
| Log centrado en objetos (piloto representacional) | `No evaluable` | Que el mini-piloto pase sus puertas |
| Etapa 2: gold de 150 documentos | `No evaluable` | Mini-piloto en nivel A |
| L3 anclaje externo por record linkage | `Exploratorio` | Etapa 2. Puerta: si vincula <12 % del corpus, L4 no se construye |
| L4 modelo de estados con canal mediático | `Exploratorio` | L3 |

## 4. Bloqueo actual

El único bloqueo operativo es externo: revisión de cierre por Claude y luego
ejecutar A y B en tareas nuevas sin contexto.
La falta de anotadores humanos impide claims de fiabilidad humana, pero no la
referencia provisional IA-first. Ningún baseline se puntúa antes del lock de esa
referencia.

## 5. Límites declarados, que ningún resultado futuro elimina

1. **La temporalidad del corpus no está identificada.** 65 % del corpus es
   2022–2026; el crecimiento es compositivo (×16 en medios distintos, ×2 en
   documentos por medio) y no hay evidencia de *link rot*. El corpus **no permite
   separar** cambios de incidencia real de cambios en la probabilidad de
   recuperación documental. Latencia, cierre y reactivación no son estimables sin
   un segundo marco de observación con denominador externo.
2. **Un nivel C detiene, no sentencia.** Con 30 documentos no se puede demostrar
   que el acto «no es identificable en prensa». El abandono definitivo exige
   réplica con codebook revisado y muestra nueva.
3. **OCEL es infraestructura, no ontología.** La pertenencia graduada, los
   recubrimientos blandos y las relaciones procesuales tipadas son extensión que
   hay que diseñar y validar encima.

# Estado de OCMO

**Fecha:** 2026-07-25. Responde: **qué está completo, qué falta, qué bloquea.**

---

## 1. Estado global: DISEÑADO Y SELLADO, NO EJECUTADO

El instrumento del primer experimento humano está terminado, auditado y sellado
por hash. **No se ha producido ni una sola anotación humana**, y ninguna se
producirá hasta que el usuario autorice.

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

## 3. Qué falta

| Falta | Estado FARO | Depende de |
|---|---|---|
| **Segundo anotador** | `No evaluable` | Decisión del usuario. **Es el bloqueo real** |
| Fase de entrenamiento ejecutada | `No evaluable` | El anotador |
| Anotación de los 30 documentos | `No evaluable` | Entrenamiento firmado por ambos |
| Cálculo de las seis puertas | `No evaluable` | Anotación |
| Log centrado en objetos (piloto representacional) | `No evaluable` | Que el mini-piloto pase sus puertas |
| Etapa 2: gold de 150 documentos | `No evaluable` | Mini-piloto en nivel A |
| L3 anclaje externo por record linkage | `Exploratorio` | Etapa 2. Puerta: si vincula <12 % del corpus, L4 no se construye |
| L4 modelo de estados con canal mediático | `Exploratorio` | L3 |

## 4. Bloqueo único

**No hay segundo anotador.** Sin él no hay fiabilidad y el protocolo no puede
ejecutarse. No es un problema de datos ni de código: los 30 documentos existen,
los paquetes están generados y verificados, y el análisis está implementado y
probado.

Requisitos del segundo anotador, en `Trabajo/.../MATERIALES_POR_DESTINO.md` §3:
ciego a hipótesis, a resultados de HEBRA y FTD, a la arquitectura OCMO y a las
respuestas del otro; **no** ciego al tema general.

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

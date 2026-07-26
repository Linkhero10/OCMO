# Start Here — OCMO

**Qué es.** OCMO —*arquitectura centrada en objetos con modelo de observación*— es
la propuesta de tercera generación para reconstruir procesos socioambientales
desde prensa. Nace de una revisión adversarial que refutó las dos anteriores
(HEBRA y FTD) y **cambia la unidad de análisis**: el átomo deja de ser el
documento y pasa a ser el **acto contencioso**.

**Estado: v1.2 SELLADA E HISTÓRICA; v1.3.1 CORREGIDA Y BLOQUEADA ANTES DE
ADJUDICACIÓN.** La v1.3 original se conserva. La muestra y los paquetes A/B no
cambiaron; la regla de decisión, el alcance de STOP y la abstención automática se
precisaron antes de observar resultados. Leer `ESTADO.md` y la adenda v1.3.1.

## Apertura austera

1. Leer este archivo.
2. Leer `ESTADO.md` — qué está completo, qué falta, qué bloquea el avance.
3. Leer `_FARO/memory-bank/active-context.md`.
4. Ir al artefacto exacto por `_FARO/repo_index/artifact_map.yaml`.

**No leer `Auditoria/tercera_generacion_2026_07_24/subagentes/` completo**: son
siete informes largos. Están resumidos en el informe consolidado.

## La arquitectura, en cinco capas

```
   L4  Modelo de estados + canal mediático   (solo donde las anclas lo identifiquen)
   L3  Anclaje externo por record linkage    (e-SEIA / SMA / Tribunales / D. Oficial)
   L2  Vistas de proceso: institucional y contenciosa, y su desalineación
   L1  Log de eventos centrado en objetos    (un evento pertenece a varios objetos)
   L0  Correferencia de actos                (documento → acto, muchos a muchos)
```

**Regla de orden:** cada capa debe ser evaluable antes de que la siguiente dependa
de ella. Hoy solo está en juego **L0**, ampliada experimentalmente desde acto a
`evento_narrado` en la especificación v1.3.

## Las cinco zonas

| Zona | Qué contiene aquí |
|---|---|
| `Fuentes/` | Punteros al corpus y a la auditoría HEBRA/FTD. **Sin copias**: ver `Fuentes/README.md` |
| `Trabajo/` | v1.2 histórica y `piloto_eventos_v1_3_2026_07_26/`, implementación TDD IA-first |
| `Productos/` | El informe consolidado de tercera generación, versión de uso |
| `Auditoria/` | El estudio completo que produjo OCMO: comité adversarial, descriptivos del corpus, informes y sus correcciones |
| `_FARO/` | Memoria, decisiones, índices y propuestas de skills |

## Jerarquía de afirmaciones

Rige todo el proyecto y evita volver a confundir teoría, arquitectura y evidencia:

| Estatus | Afirmación |
|---|---|
| **Razonablemente establecido** | Una única partición documental es insuficiente para representar a la vez las identidades institucional y contenciosa |
| **Hipótesis representacional fuerte** | Un log centrado en objetos con múltiples vistas las representa mejor |
| **Hipótesis empírica no probada** | Los actos y objetos pueden extraerse con fiabilidad suficiente de este corpus |
| **Hipótesis causal más exigente** | Un modelo mediático más anclas institucionales permite inferir estados latentes |

**Solo la primera está cerca de estar demostrada.**

## Lo siguiente

Ejecutar A y B en tareas nuevas sin contexto usando únicamente las entregas
locales autocontenidas. La validación humana se difiere hasta obtener señal de
viabilidad. Ver `ESTADO.md`.

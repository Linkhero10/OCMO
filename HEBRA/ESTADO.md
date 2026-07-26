# Estado de HEBRA

**Fecha:** 2026-07-25. Este archivo responde tres preguntas para cualquiera que
llegue sin contexto: **qué está completo, qué falta y por qué se detuvo.**

---

## 1. Estado global: SUSPENDIDO

HEBRA no continúa como línea de desarrollo. **No por fallo de implementación
—que funciona y está verificada— sino por una insuficiencia estructural del
objeto que define.**

**El argumento, en una frase:** la identidad de un proceso tiene dos formas que
no coinciden —institucional (expediente) y contenciosa (disputa)—, y ni una
partición ni un árbol de particiones anidadas puede representar ambas. HEBRA
produce un árbol. Demostración completa en
`OCMO/Auditoria/tercera_generacion_2026_07_24/INFORME_CONSOLIDADO_TERCERA_GENERACION.md` §2.1.

**Qué NO significa suspendido:** no se borra, no se reescribe la historia, no se
retiran sus artefactos. Su evidencia sostiene el diagnóstico que la sucede.

---

## 2. Qué está completo

| Componente | Estado FARO | Evidencia |
|---|---|---|
| v1: grafo, umbral y componentes conexos | `Confirmado` | `Auditoria/diagnosticos_h0000/` (12 artefactos + lock) |
| Validación ciega de H0000, 104 pares, 2 modelos | `Confirmado` | `Auditoria/validacion_ciega_h0000/` |
| Adjudicación experta provisional por IA | `Confirmado` como ejercicio; `expert_review_provisional_ai` | `Auditoria/adjudicacion_experta/` |
| v2: diccionario de subhilos + jerarquía | `Confirmado`, congelado por `FROZEN.json` | `Trabajo/hebra_v2/` |
| Benchmark fuera de muestra de v2 | `Confirmado` — **resultado 0 %, reportado como fracaso** | `Trabajo/hebra_v2/out_of_sample_benchmark/` |
| v3: extractor general sobre `llm_project_name` | `Confirmado` | `Trabajo/hebra_v3/` |
| Validación fuera de muestra de v3 | `Confirmado` | `Trabajo/hebra_v3/OUT_OF_SAMPLE_VALIDATION_V3_2026_07_23.md` |
| Cierre metodológico conjunto con FTD | `Confirmado`, con dos rondas de corrección externa | `Auditoria/cierre_metodologico_2026_07_23/` |
| Entrega para revisión externa | `Confirmado` | `Productos/entrega_para_revision/` |

## 3. Qué sobrevive y debe reutilizarse

Estas piezas **no fueron refutadas** y varias ya están dentro de OCMO:

1. **Trazabilidad por asignación** (`objeto_original`, `clave_canonica`,
   `regla_aplicada`, `fuente`, `bridge_crossings.csv`). Hizo posible auditar el
   sistema desde fuera.
2. **Abstención explícita como esquema de datos** — «nunca un `null` silencioso».
   Sobrevive la forma; **no** su interpretación: la abstención por falta de
   proyecto resultó ser un sesgo de representación, no prudencia.
3. **La negativa a coronar un algoritmo comunitario**, sostenida con evidencia
   propia (pureza intra máxima ~68 %).
4. **La negativa a fusionar automáticamente los puentes** que cruzan subhilos.
5. **La multipertenencia de v2** — el único mecanismo de HEBRA o FTD que escapa a
   la restricción de partición. Es el germen del log centrado en objetos de OCMO.
6. **El benchmark fuera de muestra con resultado 0 %** y su lectura honesta.

## 4. Qué está refutado y no debe reutilizarse

| Pieza | Por qué |
|---|---|
| Subhilo como clase de equivalencia de un **nombre** | No monótona respecto de la identidad procesual. Con coincidencia exacta: 1.409 grupos, 76 % unitarios; con fusión mínima: 575 grupos, uno absorbe 379 documentos. El 65,7 % del corpus cambia de grupo entre ambos extremos |
| Macrohilo como **clausura transitiva** de una similitud | ARI 0,05 bajo *edge-drop* del 10 %, según la evidencia que el propio diseño cita |
| La abstención por falta de proyecto leída como prudencia | Falta en bahía (47,2 %), salar (30,3 %) y repertorio de movilización; no falta en el repertorio institucional. Es sesgo, no cautela |
| ARI/NMI como métrica del objeto | Están definidas sobre las particiones producidas, pero carecen de validez de constructo respecto de un recubrimiento |

## 5. Qué falta, y no se hará aquí

Estas tareas quedaron abiertas y **se hereda su necesidad a OCMO**, no a HEBRA:

- Muestreo del estrato `inter_subhilo` **no condicionado a la existencia de arista**
  (la cobertura actual es 0,4–2 % del universo).
- Evaluación de la abstención **por documento**, no por pares (4 documentos, no 52 pares).
- Reescritura del Nivel B separando la pregunta normativa de la de verificación.

Están registradas como C1–C12 en el cierre metodológico.

## 6. Bloqueos

Ninguno técnico. El bloqueo es **conceptual y está resuelto por decisión**: no se
invierte más en una arquitectura de particiones. Ver
`_FARO/memory-bank/decisions.jsonl`, decisión `dec-2026-07-24-hebra-suspendido`.

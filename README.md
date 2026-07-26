# Reconstrucción de procesos socioambientales — HEBRA y OCMO

Repositorio de dos proyectos FARO independientes sobre la misma pregunta: **cómo
reconstruir procesos socioambientales largos a partir de noticias de prensa
chilena**. Se separan a propósito para que se pueda auditar por git quién cambió
qué en cada línea.

**FARO** = Flujo Auditable, Reproducible y Ordenado. Protocolo general en
`D:\FARO_GLOBAL\FARO.md`; proyecto matriz en
`D:\Analisis conflictos\01_proyecto_universidad`.

---

## Dónde está esto

```
09_metodologia/faro_model_research/competition/
├── FTD/          otro sistema, repositorio propio sin remoto
└── hebra-ocmo/   ← este repositorio (github.com/Linkhero10/hebra-fable5)
    ├── HEBRA/
    └── OCMO/
```

**Un solo clon.** Hasta el 2026-07-25 existían dos del mismo repositorio —uno en
`competition/fable5/` y otro en `competition/comparativa/revision GPT/hebra-fable5/`—
y eso hizo que un commit quedara invisible en la copia que se estaba mirando. Se
consolidaron en este. Si aparece otro clon, bórralo o sincronízalo: no trabajes en dos.

## Los dos proyectos

| | [`HEBRA/`](HEBRA/START_HERE.md) | [`OCMO/`](OCMO/START_HERE.md) |
|---|---|---|
| **Qué es** | Primera propuesta: el proceso como **árbol de dos niveles** sobre documentos | Tercera generación: el proceso como **recubrimiento sobre actos**, con modelo de observación |
| **Unidad de análisis** | El documento de prensa | El acto contencioso datado |
| **Estado** | **SUSPENDIDO** — superado conceptualmente | **DISEÑADO Y SELLADO, NO EJECUTADO** |
| **Qué falta** | Nada: no continúa | Un segundo anotador |
| **Empezar por** | `HEBRA/ESTADO.md` | `OCMO/ESTADO.md` |

**No son versiones del mismo sistema.** OCMO no mejora HEBRA: cambia el objeto.
El argumento que lleva de uno a otro está en
[`OCMO/Productos/informe_consolidado/`](OCMO/Productos/informe_consolidado/).

---

## Estructura: las cinco zonas FARO V4

Ambos proyectos tienen la misma forma. La regla es que **una persona encuentre
fuentes, trabajo y productos sin navegar infraestructura**.

| Zona | Qué contiene | Qué NO contiene |
|---|---|---|
| `Fuentes/` | Punteros a lo externo | Datos. El corpus no se versiona |
| `Trabajo/` | Código y módulos del dominio | Resultados |
| `Productos/` | Entregables | Trabajo en curso |
| `Auditoria/` | Evidencia, metodología ejecutada, decisiones, revisiones | Código de producción |
| `_FARO/` | Memoria, decisiones, índices, DAG, skills | Contenido del proyecto |

Y en la raíz de cada uno: `START_HERE.md`, `FARO.md`, `ESTADO.md`.

## Cómo orientarse en dos minutos

1. `<PROYECTO>/START_HERE.md` — qué es y cómo navegarlo.
2. `<PROYECTO>/ESTADO.md` — **qué está completo, qué falta, qué bloquea y por qué**.
3. `<PROYECTO>/_FARO/repo_index/artifact_map.yaml` — la ruta canónica de cada artefacto.
4. `<PROYECTO>/_FARO/memory-bank/decisions.jsonl` — por qué se tomó cada decisión.

**No abrir carpetas al azar.** `HEBRA/Auditoria/outputs_v1/` son 65 artefactos de
corrida y `OCMO/Auditoria/tercera_generacion_2026_07_24/subagentes/` son siete
informes largos. Ambos están resumidos.

## Verificación de sellos

Siempre sobre el **blob de Git**, nunca sobre la copia de trabajo:

```bash
git show HEAD:ruta/al/archivo | sha256sum
```

En Windows el checkout convierte los finales de línea a CRLF y `sha256sum` sobre
el archivo en disco devuelve otro valor. **Eso no indica alteración.** Es el mismo
fenómeno que el informe de cierre documentó en su §1.3.

## Qué nunca entra a este repositorio

Es público y trabaja con notas de prensa de terceros.

- Texto de las noticias. Los paquetes de anotación se **regeneran** de forma determinista.
- El corpus, los embeddings y cualquier modelo.
- Sales y mapas de cegamiento. Viven en `_local_no_versionar/`, excluida por `.gitignore`.
- Respuestas de anotadores.

## Trazabilidad de la migración

Este repositorio se reestructuró a FARO V4 el 2026-07-25. Cada archivo movido
está en [`MAPA_DE_MIGRACION.csv`](MAPA_DE_MIGRACION.csv) con su hash, y la
justificación en [`MAPA_DE_MIGRACION.md`](MAPA_DE_MIGRACION.md).
**243 de 243 archivos con contenido idéntico antes y después**: la reorganización
fue puramente topológica.

## Estado de un vistazo

```bash
python OCMO/Trabajo/minipiloto_actos_2026_07_25/scripts/auditoria_final.py
```

Devuelve 0 solo si pasan las 134 comprobaciones, incluida la prueba de
integración de extremo a extremo. Es la forma más rápida de saber si algo se rompió.

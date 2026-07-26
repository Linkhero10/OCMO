# Migración a FARO V4 — qué se movió, a dónde y por qué

**Fecha:** 2026-07-25. **Alcance:** 243 archivos versionados + una carpeta local
no versionada. **Reescritura de historia: ninguna.** Todo se movió con `git mv`.

**Verificación:** el hash SHA-256 del blob de cada archivo se comparó antes (en
`HEAD`, ruta antigua) y después (en el índice, ruta nueva).
**243 de 243 idénticos.** El registro completo, archivo por archivo, está en
[`MAPA_DE_MIGRACION.csv`](MAPA_DE_MIGRACION.csv).

---

## 1. Por qué

El repositorio había crecido hasta ser **proyectos dentro de proyectos**: tres
versiones de HEBRA, su validación, el cierre metodológico conjunto con FTD, la
revisión adversarial de tercera generación y el instrumento de un experimento
humano, todo mezclado en una raíz plana de 15 archivos sueltos y 11 carpetas sin
jerarquía declarada.

FARO V4 separa **la estructura visible** (lo que una persona necesita encontrar)
de **la infraestructura** (lo que una IA necesita consultar). Cinco zonas:
`Fuentes/ Trabajo/ Productos/ Auditoria/ _FARO/`.

Y se separan **dos proyectos**, no uno: HEBRA y OCMO no son versiones del mismo
sistema —cambian la unidad de análisis—, y tenerlos aparte permite auditar por
git quién cambió qué en cada línea.

## 2. Criterio de clasificación

Aplicado tal como lo define `FARO_GLOBAL/docs/faro_v4_flexible_projects.md`:

| Zona | Definición | Ejemplo de esta migración |
|---|---|---|
| `Fuentes` | Originales y datos recibidos. No se sobrescriben | El corpus **no se movió**: es del proyecto matriz. La zona solo contiene punteros |
| `Trabajo` | Módulos propios del dominio | `src/`→`HEBRA/Trabajo/src_v1/`; el mini-piloto entero |
| `Productos` | Entregables y exportaciones | `entrega_hebra_para_revision/`; el informe consolidado |
| `Auditoria` | Evidencia, metodología ejecutada, decisiones, revisiones y QA | Diagnósticos sellados, validaciones ciegas, informes de fase, el comité adversarial |
| `_FARO` | Memoria, índices, DAG, propuestas de skills | Creada nueva; **no se movió nada aquí**, porque no existía |

## 3. Decisiones de clasificación que podrían discutirse

Se registran porque otro revisor competente podría decidir distinto.

**(a) El mini-piloto se movió entero a `Trabajo/`, sin fragmentar.**
FARO trata como **unidad atómica** una codebase coherente con scripts, tests y
rutas internas, y la mueve a una sola zona. El mini-piloto lo es: sus scripts
resuelven rutas desde `__file__` y su manifiesto sella rutas relativas a la
carpeta. Fragmentarlo habría roto ambos. *Alternativa defendible:* separar el
codebook a `Auditoria/` por ser normativo. Se descartó porque partiría el sello.

**(b) `tercera_generacion_2026_07_24/` fue a `Auditoria/`, no a `Productos/`.**
Es el **estudio** que produjo OCMO, no el entregable. El entregable —el informe
consolidado— sí se separó a `Productos/informe_consolidado/`, y el generador que
lo produce quedó en `Auditoria/.../scripts/consolidar.py`.

**(c) `outputs/` (65 artefactos) fue a `Auditoria/`, no a `Productos/`.**
Son evidencia de corrida de v1 —coberturas, sellos, notas— no entregables.

**(d) El cierre metodológico conjunto HEBRA+FTD quedó en `HEBRA/Auditoria/`.**
Audita ambos sistemas, pero FTD vive en otro repositorio
(`Linkhero10/gpt5.6sol-ftd-core`). OCMO lo **referencia** desde `Fuentes/`, no lo
copia: FARO prohíbe duplicar evidencia entre proyectos.

**(e) El README y LINAJE anteriores se conservaron como
`HEBRA/Auditoria/informes/*_legacy.md`.** Eran el mapa FARO de la estructura
anterior. Borrarlos habría eliminado la explicación de por qué las cosas estaban
donde estaban.

## 4. Qué se rompió al mover, y cómo se arregló

Dos scripts tenían rutas absolutas al árbol anterior:

| Script | Problema | Arreglo | Verificación |
|---|---|---|---|
| `tercera_generacion/scripts/consolidar.py` | `BASE` absoluta | `BASE = Path(__file__).resolve().parent.parent`; destino apunta a `Productos/informe_consolidado/` | Ejecutado: regenera el informe con sus 13 anclas |
| `tercera_generacion/scripts/descriptivos.py` | Salida absoluta | Salida relativa al script | Ejecutado: regenera los descriptivos |

**El mini-piloto no necesitó cambios**: ya resolvía todo desde `__file__`.
Verificado después del movimiento: `auditoria_final.py` sigue devolviendo
**134 comprobaciones, 0 fallos**.

## 5. Lo que no se movió

| Qué | Dónde sigue | Por qué |
|---|---|---|
| `_local_no_versionar/` del mini-piloto | Acompañó al mini-piloto por sistema de archivos | Está en `.gitignore`: `git mv` no la habría movido, y contiene el texto de prensa, la sal y las respuestas vacías |
| El corpus de 3.742 | Proyecto matriz | Nunca estuvo aquí |
| El repositorio de FTD | `Linkhero10/gpt5.6sol-ftd-core` | Proyecto separado |
| La historia de git | Intacta | No se reescribió nada |

## 6. Qué se creó nuevo

No solo se movieron carpetas. Cada proyecto recibió:

- `START_HERE.md` — entrada con apertura austera.
- `ESTADO.md` — **qué está completo, qué está refutado, qué sobrevive, qué falta y
  qué bloquea**, con estado FARO por componente.
- `FARO.md` — las cuatro puertas instanciadas para ese proyecto.
- `README.md` por zona — qué contiene, qué no, y qué no hacer.
- `_FARO/project.yaml` — declaración schema 4.
- `_FARO/memory-bank/` — `decisions.jsonl` (**21 decisiones con su justificación y
  artefactos afectados**), `active-context.md`, `next-actions.md`, `current-handoff.md`.
- `_FARO/repo_index/` — `artifact_map.yaml` y `pipeline_dag.yaml`.
- `_FARO/propuestas/skills/` — una skill local por proyecto, candidata a promoción
  global, escrita desde los fallos reales de este trabajo.

## 7. Cómo verificar esta migración

```bash
# ningún contenido cambió
python -c "import csv;r=list(csv.DictReader(open('MAPA_DE_MIGRACION.csv',encoding='utf-8')));print(sum(1 for x in r if x['contenido_identico']=='si'),'/',len(r))"

# el instrumento sigue sano
python OCMO/Trabajo/minipiloto_actos_2026_07_25/scripts/auditoria_final.py

# la historia sobrevive
git log --follow --oneline -- OCMO/Trabajo/minipiloto_actos_2026_07_25/CODEBOOK_ACTOS_V1.md
```

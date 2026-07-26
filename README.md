# OCMO — arquitectura centrada en objetos con modelo de observacion

**Estado: DISENADO Y SELLADO, NO EJECUTADO.** No existe ni una sola anotacion humana.

Tercera generacion. Nace de una revision adversarial que refuto a HEBRA y a FTD, y
**cambia la unidad de analisis**: el atomo deja de ser el documento y pasa a ser el
**acto contencioso datado**.

```
   L4  Modelo de estados + canal mediatico   (solo donde las anclas lo identifiquen)
   L3  Anclaje externo por record linkage    (e-SEIA / SMA / Tribunales / D. Oficial)
   L2  Vistas de proceso: institucional y contenciosa, y su desalineacion
   L1  Log de eventos centrado en objetos    (un evento pertenece a varios objetos)
   L0  Correferencia de actos                (documento -> acto, muchos a muchos)
```

Cada capa debe ser evaluable antes de que la siguiente dependa de ella. Hoy solo esta
en juego **L0**.

## Empezar por

1. [`START_HERE.md`](START_HERE.md) — que es y como navegarlo.
2. [`ESTADO.md`](ESTADO.md) — **que esta completo, que falta y que bloquea**.
3. `_FARO/memory-bank/decisions.jsonl` — registro acumulativo de decisiones y justificaciones.

Para entender visualmente qué se espera construir, abrir
`Productos/prototipo_visual_ocmo/index.html`. Es una simulación con datos
ficticios y separa explícitamente visión, implementación y evidencia.

## Estado de un vistazo

```bash
python Trabajo/minipiloto_actos_2026_07_25/scripts/auditoria_final.py
```

Devuelve 0 solo si pasan las 134 comprobaciones, incluida la prueba de integracion de
extremo a extremo. Es la forma mas rapida de saber si algo se rompio.

## Bloqueo unico

**Falta el segundo anotador.** Todo lo demas esta listo: 30 documentos seleccionados,
paquetes ciegos generados y verificados (30/30 con texto identico entre A y B),
codebook v1.2 sellado y analisis implementado y probado.

## Lo que este proyecto NO puede afirmar hoy

La temporalidad del corpus **no esta identificada**: no permite separar cambios de
incidencia real de cambios en la probabilidad de recuperacion documental. Latencia,
cierre y reactivacion no son estimables sin un segundo marco de observacion. Ver
`ESTADO.md` seccion 5.

## Los tres proyectos hermanos

```
09_metodologia/faro_model_research/competition/
├── FTD/     Fine Trajectory Detection — trayectorias por comparacion de pares
├── HEBRA/   Agrupamiento jerarquico — arbol de dos niveles sobre documentos
└── OCMO/    Tercera generacion — recubrimiento sobre actos, con modelo de observacion
```

**HEBRA y FTD son competidores**: dos propuestas rivales sobre la misma pregunta,
desarrolladas por separado y sometidas a una revision ciega comun. **OCMO no es una
version de ninguna**: nace de refutar a las dos y cambia la unidad de analisis.

Cada uno es un **repositorio git local independiente**, sin remoto. La separacion
existe para que se pueda auditar por git quien cambio que en cada linea sin que un
proyecto arrastre al otro.

## Las cinco zonas FARO V4

| Zona | Contiene | No contiene |
|---|---|---|
| `Fuentes/` | Punteros a lo externo | Datos. El corpus no se versiona |
| `Trabajo/` | Codigo y modulos del dominio | Resultados |
| `Productos/` | Entregables | Trabajo en curso |
| `Auditoria/` | Evidencia, metodologia ejecutada, decisiones, revisiones | Codigo de produccion |
| `_FARO/` | Memoria, decisiones, indices, DAG, skills | Contenido del proyecto |

## Verificacion de sellos

Siempre sobre el **blob de Git**, nunca sobre la copia de trabajo:

```bash
git show HEAD:ruta/al/archivo | sha256sum
```

En Windows el checkout convierte los finales de linea a CRLF y `sha256sum` sobre el
archivo en disco devuelve otro valor. **Eso no indica alteracion.**

## Historia compartida

Ambos repositorios conservan los **27 commits** del repositorio del que salieron, asi
que `git log --follow` sigue funcionando sobre cualquier archivo anterior a la
separacion. El registro de la reorganizacion previa esta en `MAPA_DE_MIGRACION.md`.

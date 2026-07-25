# Materiales: estados, destinos y aislamiento

Documento armonizado con `README.md`, `INSTRUCCIONES_ANOTADORES.md` y
`FREEZE_MANIFEST_MINIPILOTO.txt`. Si alguno discrepa de este, **manda este** y hay que corregir
el otro; `scripts/auditoria_final.py` comprueba la consistencia entre los cuatro.

---

## 1. Cuatro estados de archivo

La distinción importa porque determina quién puede escribir, cuándo, y qué invalida la corrida.

| Estado | Qué es | Quién escribe | Cuándo se sella |
|---|---|---|---|
| **Insumo local inmutable** | Material generado una vez, con texto de prensa o cegamiento. No se versiona | Nadie, tras generarse | Hash declarado en el manifiesto al generarse |
| **Plantilla congelada** | Documento normativo o esquema vacío. Versionado | Nadie, tras el sello | Hash sobre blob de Git, ya sellado |
| **Copia de trabajo** | Hoja que el anotador está llenando, en su carpeta | Solo su anotador | No sellada mientras se trabaja |
| **Resultado sellado** | Copia de trabajo entregada y cerrada | Nadie | Hash **al recibirse**, antes de calcular métricas |

**Regla dura:** una copia de trabajo pasa a resultado sellado **en el momento de la entrega**, y
su hash se calcula **antes** de que nadie mire la hoja del otro anotador. Una hoja modificada
después del sello no se reporta: se registra la corrección aparte.

---

## 2. Lo que recibe cada anotador

**Cuatro archivos propios y cuatro comunes.**

### Cuatro propios (uno por anotador, en su carpeta)

| Archivo | Estado | Contenido |
|---|---|---|
| `PAQUETE_ANOTADOR_X.csv` | insumo local inmutable | Los 30 documentos con texto, uid propio, orden propio |
| `RESPUESTAS_ANOTADOR_X.csv` | copia de trabajo → resultado sellado | Hoja vacía, **21 columnas** |
| `REGISTRO_TIEMPOS_X.csv` | copia de trabajo → resultado sellado | Precargada con sus 30 uid |
| `BITACORA_ANOTADOR_X.md` | copia de trabajo → resultado sellado | Vacía, texto libre |

### Cuatro comunes (idénticos para ambos)

| Archivo | Estado |
|---|---|
| `CODEBOOK_ACTOS_V1.md` (v1.2) | plantilla congelada |
| `GLOSARIO_SIGLAS.md` | plantilla congelada |
| `INSTRUCCIONES_ANOTADORES.md` | plantilla congelada |
| `FASE_ENTRENAMIENTO.md` | plantilla congelada |

### Material de entrenamiento, antes de lo anterior

| Archivo | Estado | Nota |
|---|---|---|
| `PAQUETE_ENTRENAMIENTO.csv` | insumo local inmutable | **Mismos 5 documentos y mismos uid para ambos.** Fuera de la muestra evaluada |
| `RESPUESTAS_ENTRENAMIENTO_X.csv` | copia de trabajo | Una por anotador; **excluida de toda métrica** |
| `ACTA_ENTRENAMIENTO.md` | copia de trabajo → resultado sellado | Conjunta, con las confirmaciones firmadas |

**Los paquetes evaluados no se entregan hasta que el acta esté firmada por los dos.**

---

## 3. Lo que NO recibe ningún anotador

| Archivo | Por qué |
|---|---|
| `sal_cegamiento.json` | Permite reconstruir el mapa uid→documento |
| `MAPA_CEGAMIENTO_PRIVADO.csv` | Es ese mapa |
| El paquete, las respuestas, los tiempos o la bitácora del otro | Aislamiento |
| `MUESTRA_MINIPILOTO.csv` | Revela por qué **eje de dificultad** fue elegido cada documento; saberlo sesga la lectura |
| `MUESTRA_ENTRENAMIENTO.csv` | Ídem, para el entrenamiento |
| `PLAN_ANALISIS_FIABILIDAD.md` | Revela qué se mide y en qué estratos |
| `CRITERIOS_GO_NO_GO.md` | Revela las puertas y las hipótesis de fracaso |
| `DECISIONES_CONGELADAS.md`, `ESQUEMA_RESULTADOS.md`, `PREPARACION_ETAPA_2.md` | Revelan diseño posterior |
| Todo el material de tercera generación, HEBRA y FTD | Ciego a hipótesis, resultados previos y arquitectura |

**Lo que sí conoce el segundo anotador:** el tema general —conflictos socioambientales de la
transición energética en Chile— y que se prueba si dos personas coinciden al identificar actos.
Conocer el dominio mejora la anotación; conocer las hipótesis la sesga.

---

## 4. Archivos que permanecen solo en local

`_local_no_versionar/`, excluida por `.gitignore`. Sus SHA-256 se declaran como comentario en
el manifiesto, para trazabilidad sin publicar contenido.

| Archivo | Estado | Motivo |
|---|---|---|
| `sal_cegamiento.json` | insumo inmutable | Material de cegamiento |
| `MAPA_CEGAMIENTO_PRIVADO.csv` | insumo inmutable | Mapa de desanonimización |
| `PAQUETE_ANOTADOR_A.csv` / `_B.csv` | insumo inmutable | Texto de prensa de terceros |
| `PAQUETE_ENTRENAMIENTO.csv` | insumo inmutable | Ídem |
| `RESPUESTAS_ANOTADOR_A.csv` / `_B.csv` | trabajo → sellado | Datos de anotación humana |
| `RESPUESTAS_ENTRENAMIENTO_A.csv` / `_B.csv` | trabajo | Excluidas de métricas |
| `REGISTRO_TIEMPOS_A.csv` / `_B.csv` | trabajo → sellado | Ídem |
| `BITACORA_ANOTADOR_A.md` / `_B.md`, `ACTA_ENTRENAMIENTO.md` | trabajo → sellado | Ídem |
| `anotador_A/`, `anotador_B/` | — | Carpetas de trabajo separadas |

---

## 5. Lo que sí está en el repositorio público

Documentos normativos, plantillas vacías, paquetes **sin texto**, registro de la muestra sin
identificadores, scripts y manifiesto. Ningún texto de prensa, ninguna respuesta, ningún
identificador de documento, ningún material de cegamiento.

---

## 6. Verificación antes de entregar

```bash
python scripts/auditoria_final.py     # exit 0 = apto para congelar
```

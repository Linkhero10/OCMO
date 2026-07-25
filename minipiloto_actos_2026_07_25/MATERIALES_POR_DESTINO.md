# Materiales: qué recibe cada anotador y qué permanece solo en local

---

## 1. Lo que recibe cada anotador

Cada uno recibe **cuatro archivos suyos** más **dos comunes**. Nada más.

| Archivo | Anotador A | Anotador B | Contenido |
|---|---|---|---|
| `PAQUETE_ANOTADOR_A.csv` | ✅ | ❌ | 30 documentos con texto completo, uid `MPA-…` |
| `PAQUETE_ANOTADOR_B.csv` | ❌ | ✅ | los **mismos** 30 documentos, uid `MPB-…`, otro orden |
| `RESPUESTAS_ANOTADOR_X.csv` | ✅ propia | ✅ propia | hoja vacía, 19 columnas |
| `REGISTRO_TIEMPOS_X.csv` | ✅ propia | ✅ propia | precargada con sus 30 uid |
| `BITACORA_ANOTADOR_X.md` | ✅ propia | ✅ propia | vacía, texto libre |
| `CODEBOOK_ACTOS_V1.md` | ✅ | ✅ | idéntico para ambos, sellado |
| `INSTRUCCIONES_ANOTADORES.md` | ✅ | ✅ | idénticas para ambos |

**Se entrega en la carpeta propia de cada uno:** `_local_no_versionar/anotador_A/` y
`_local_no_versionar/anotador_B/`. Nunca en una ruta compartida.

## 2. Lo que NO recibe ningún anotador

| Archivo | Por qué |
|---|---|
| `sal_cegamiento.json` | Permite reconstruir el mapa uid→documento |
| `MAPA_CEGAMIENTO_PRIVADO.csv` | Es ese mapa |
| El paquete del otro anotador | Aislamiento |
| Las respuestas, tiempos o bitácora del otro | Aislamiento |
| `MUESTRA_MINIPILOTO.csv` | Contiene los **ejes de dificultad** por documento: saber que un documento fue elegido por «candidato a retrospectivo» sesga la lectura |
| `PLAN_ANALISIS_FIABILIDAD.md` | Contiene las métricas y los estratos: revela qué se está midiendo y dónde |
| `CRITERIOS_GO_NO_GO.md` | Contiene las puertas y las hipótesis de fracaso |
| `DECISIONES_CONGELADAS.md` | Ídem |
| `PREPARACION_ETAPA_2.md` | Revela el diseño posterior |
| `ESQUEMA_RESULTADOS.md` | El anotador no necesita el esquema de análisis; le basta su hoja |
| Todo el material de tercera generación, HEBRA y FTD | Punto 9 del encargo: ciego a hipótesis, resultados previos y arquitectura |

**Lo que sí puede conocer el segundo anotador:** el tema general —conflictos socioambientales de
la transición energética en Chile— y que se está probando si dos personas coinciden al
identificar actos. Conocer el dominio mejora la anotación; conocer las hipótesis la sesga.

## 3. Archivos que permanecen SOLO en local, nunca en el repositorio

`_local_no_versionar/`, excluida por `.gitignore`:

| Archivo | Motivo |
|---|---|
| `sal_cegamiento.json` | Material de cegamiento |
| `MAPA_CEGAMIENTO_PRIVADO.csv` | Mapa de desanonimización |
| `PAQUETE_ANOTADOR_A.csv` | Contiene texto de prensa de terceros |
| `PAQUETE_ANOTADOR_B.csv` | Ídem |
| `RESPUESTAS_ANOTADOR_A.csv` / `_B.csv` | Datos de anotación humana |
| `REGISTRO_TIEMPOS_A.csv` / `_B.csv` | Ídem |
| `BITACORA_ANOTADOR_A.md` / `_B.md` | Ídem |
| `anotador_A/` y `anotador_B/` | Carpetas de trabajo separadas |

Sus SHA-256 se declaran como comentario en `FREEZE_MANIFEST_MINIPILOTO.txt` para trazabilidad,
sin publicar el contenido.

## 4. Lo que sí está en el repositorio público

Documentos metodológicos, plantillas vacías, paquetes **sin texto** y scripts. Ningún texto de
prensa, ninguna respuesta, ningún identificador de documento y ningún material de cegamiento.

## 5. Verificación antes de entregar

```bash
python scripts/auditoria_final.py     # 46 comprobaciones deterministas; exit 0 = apto
```

Comprueba, entre otras cosas, que A y B contienen **los mismos 30 documentos** (SHA-256 del
texto idéntico en los 30 pares), que sus identificadores son disjuntos, que el orden difiere en
las 30 posiciones, que ninguna plantilla tiene filas y que ningún paquete filtra columnas del
corpus.

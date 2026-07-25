# Mini-piloto de anotación de actos contenciosos

**Estado: preparado y congelado. NO ejecutado.** No hay anotaciones humanas, ni simuladas, ni
generadas por IA. Ninguna hoja de respuestas contiene datos.

## Qué decide este experimento

> ¿Pueden dos anotadores humanos identificar de manera reproducible los actos contenciosos
> presentes en noticias, distinguir su estatus temporal, atribuir actores y objetos, y correferir
> menciones distintas que refieren al mismo acto?

Si esta capa no es medible, la arquitectura centrada en actos se detiene y el proyecto se
repliega al documento como unidad observable, redefiniendo su estimando como *contención
mediáticamente visible*.

## Archivos

| Archivo | Qué es |
|---|---|
| `CODEBOOK_ACTOS_V1.md` | Las reglas, **v1.2**. Congelado por hash |
| `GLOSARIO_SIGLAS.md` | Única fuente de referencia autorizada durante la anotación. Congelado |
| `FASE_ENTRENAMIENTO.md` | Fase previa obligatoria con 5 documentos fuera de la muestra |
| `MUESTRA_ENTRENAMIENTO.csv` | Registro de esos 5 documentos, sin identificadores |
| `INSTRUCCIONES_ANOTADORES.md` | Procedimiento, aislamiento, esfuerzo esperado |
| `MUESTRA_MINIPILOTO.csv` | Registro de los 30 documentos: caso, periodo, ejes de dificultad. Sin texto ni identificadores |
| `ESQUEMA_RESULTADOS.md` | Forma exacta de los datos y validaciones previas al análisis |
| `PLAN_ANALISIS_FIABILIDAD.md` | Métricas preinscritas, denominadores, estratos de error y, **fuera de las puertas**, el análisis exploratorio de transitividad |
| `CRITERIOS_GO_NO_GO.md` | Puertas, consecuencias y condiciones de abandono |
| `PLANTILLA_LOG_OBJETOS.csv` | Piloto representacional manual (borrar las filas de ejemplo) |
| `PREPARACION_ETAPA_2.md` | Gold de 150 documentos, listo pero **no ejecutable todavía** |
| `paquetes/` | Paquetes de anotador **sin texto**, para auditar el diseño |
| `scripts/generar_paquetes.py` | Regenera los paquetes completos de forma determinista |
| `FREEZE_MANIFEST_MINIPILOTO.txt` | Hashes de sellado |

## Composición de la muestra

30 documentos, 10 por caso, con los diez ejes de dificultad cubiertos en los tres:

| Eje | docs |
|---|---:|
| Múltiples acciones en el metadato | 19 |
| Decisión institucional | 18 |
| Protesta o denuncia | 16 |
| Fecha explícita en el texto | 16 |
| Sin fecha explícita | 14 |
| Texto largo (>6.000 car.) | 12 |
| Candidato a retrospectivo | 10 |
| Sin `llm_project_name` | 6 |
| Candidato a anuncio | 6 |
| Texto corto (<1.500 car.) | 4 |

Casos: Dominga (2017–2025), Bocamina (2008–2021), Quintero-Puchuncaví (2008–2023).

## Cómo generar los paquetes completos

```bash
python scripts/generar_paquetes.py
```

Escribe en `_local_no_versionar/` —excluida de git— los paquetes con texto, la sal de
cegamiento y el mapa privado. **El texto de las noticias no se versiona**: el repositorio es
público y son notas de prensa de terceros.

**La sal vive fuera del repositorio a propósito.** Si estuviera versionada, cualquiera podría
reconstruir el mapa `uid → documento` desde el script. Es la lección directa del episodio de
`_arbitraje_mapping_PRIVADO.json`.

## Verificación de hashes

Sobre el blob de Git, nunca sobre la copia de trabajo:

```bash
git show HEAD:ruta/al/archivo | sha256sum
```

Ver §5.1 del README del repositorio para el porqué.

## Antes de anotar

1. Confirmar que el codebook está sellado y no se ha modificado desde el sello.
2. Crear `_local_no_versionar/anotador_A/` y `anotador_B/`, una por persona.
3. **Ejecutar primero la fase de entrenamiento** (`FASE_ENTRENAMIENTO.md`): 5 documentos fuera
   de la muestra, anotados por separado y discutidos después, con confirmación de comprensión
   firmada por ambos. **Sin las dos firmas no se entregan los paquetes evaluados.**
4. Entregar a cada anotador **cuatro archivos propios** (paquete, respuestas, registro de
   tiempos, bitácora) y **cuatro comunes** (codebook, glosario, instrucciones, fase de
   entrenamiento). Detalle en `MATERIALES_POR_DESTINO.md`.
5. No entregar `MUESTRA_MINIPILOTO.csv` ni `MUESTRA_ENTRENAMIENTO.csv` a los anotadores:
   contienen los ejes de dificultad y sesgarían la lectura.

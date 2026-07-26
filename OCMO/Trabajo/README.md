# Trabajo — OCMO

| Módulo | Qué es | Estado |
|---|---|---|
| `minipiloto_actos_2026_07_25/` | **Unidad atómica.** El instrumento del primer experimento humano: codebook v1.2, muestra, paquetes ciegos, glosario, fase de entrenamiento, plan de análisis, criterios go/no-go, implementación del análisis y prueba de integración | Sellado, **no ejecutado** |

## Por qué el mini-piloto se movió entero

FARO trata como **unidad atómica** una codebase coherente con scripts, tests y
rutas internas relativas, y la mueve a una sola zona en vez de fragmentarla. El
mini-piloto lo es: sus scripts calculan sus rutas desde `__file__` y su manifiesto
sella rutas relativas a la carpeta. Moverlo entero preservó ambos —verificado:
la auditoría sigue devolviendo 134/0 después de la migración—.

## Cómo verificarlo ahora mismo

```bash
python minipiloto_actos_2026_07_25/scripts/auditoria_final.py
```

Devuelve 0 solo si pasan las 134 comprobaciones, que incluyen ejecutar la prueba
de integración de extremo a extremo.

## Qué NO hacer

- **No modificar el codebook v1.2.** Está sellado; cualquier cambio obliga a
  versión nueva y **muestra nueva**. No se re-anota la misma muestra con reglas
  cambiadas.
- No escribir en `_local_no_versionar/` fuera de los scripts generadores.
- No entregar la sal ni el mapa de cegamiento a ningún anotador.

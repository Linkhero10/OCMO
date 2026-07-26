# Contexto activo — OCMO

**Estado: instrumento sellado (codebook v1.2), NO ejecutado.** Última actividad:
2026-07-25.

## En una pantalla

El diseño está cerrado y auditado. El mini-piloto decide si la capa de actos (L0)
es medible por dos humanos. **No hay ni una anotación**: los siete archivos de
respuestas tienen cero filas.

## Verificación de un vistazo

```bash
python Trabajo/minipiloto_actos_2026_07_25/scripts/auditoria_final.py    # 134 comprobaciones
```

## El bloqueo

**No hay segundo anotador.** Es el único obstáculo. Todo lo demás está listo:
30 documentos seleccionados, paquetes ciegos generados y verificados (30/30 texto
idéntico entre A y B), análisis implementado y probado de extremo a extremo.

## Riesgo residual declarado

1. La temporalidad del corpus **no está identificada** y ningún resultado del
   mini-piloto la arregla.
2. El estrato E5 (documentos sin nombre de proyecto) tiene solo 6 documentos y
   **puede quedar sin potencia**; si ocurre, la cláusula de G7 se declara *no
   evaluable*, nunca «superada».
3. Todo depende de las columnas `llm_*` sin auditar.

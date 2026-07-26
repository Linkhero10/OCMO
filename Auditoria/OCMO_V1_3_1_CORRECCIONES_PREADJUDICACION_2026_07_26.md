# Auditoría de correcciones OCMO v1.3.1

**Momento:** después del lock de muestra y antes de adjudicaciones.
**Resultado observado:** ninguno. **Muestra modificada:** no.

| Hallazgo | Corrección ejecutada | Verificación |
|---|---|---|
| Umbrales presentados sin estatus de calibración | Declarados metas exploratorias no calibradas | `config/experiment_v1_3_1.json` |
| Puerta dependía de estimación puntual | GO por límite inferior; STOP por límite superior; cruce = intermedio | `src/metrics.py`, pruebas de frontera |
| STOP podía leerse como sentencia ontológica | Limitado a esta operacionalización y a L1-L4 | adenda v1.3.1 |
| Desglose por origen podía sugerir sesgo causal | Interpretación fijada como diagnóstico de dificultad | `src/baselines.py`, prueba sintética |
| Baselines no tenían abstención contractual común | Estado y ocho causas tipadas; validación obligatoria | `src/abstention.py`, esquema y runner |
| Outputs B1/B2 podían intercambiarse | `baseline_id` obligatorio y verificado | `scripts/evaluate_baselines.py` |

## Evidencia de no contaminación

- `SAMPLE_LOCK.json` conserva SHA-256
  `3a0fc1f9ab7f2d9b6802d9b9c6cd0648fa8c39e12d6c1a8f578ba0cde39f6329`.
- `EXPERIMENT_LOCK_V1_3_1.json` declara `adjudications_executed=false`,
  `reference_locked=false` y `baselines_executed=false`.
- `EXPERIMENT_LOCK.json` y `MANIFEST.json` originales no fueron modificados.
- La revisión no cambia codebook, muestra ni paquetes ciegos A/B.

## Resultado técnico

La suite v1.3.1 pasa 58 pruebas sintéticas. Esto demuestra consistencia del
contrato, no desempeño empírico. La siguiente acción no es ajustar parámetros:
es una revisión independiente de esta corrección y, si no detecta un bloqueo,
las dos adjudicaciones ciegas ya preparadas.

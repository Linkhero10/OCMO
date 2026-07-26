# OCMO v1.3 — piloto rápido IA-first

Paquete experimental para decidir pronto si la unidad `evento_narrado` es medible
y útil antes de invertir en anotación humana o en las capas L1-L4. La muestra está
sellada; las adjudicaciones y los baselines aún no se han ejecutado. La ejecución
se rige por la adenda v1.3.1 y `config/experiment_v1_3_1.json`; los artefactos v1.3
originales permanecen como historia inmutable.

## Orden de ejecución

1. Entregar `_local_no_versionar/ENTREGA_AI_A/` a un modelo sin contexto previo.
2. Entregar `_local_no_versionar/ENTREGA_AI_B/` a otro modelo independiente.
3. Guardar sus JSON como `RESPUESTA_AI_A.json` y `RESPUESTA_AI_B.json` en
   `_local_no_versionar/`.
4. Ejecutar `python scripts/integrate_reference.py prepare-resolver`.
5. Ejecutar `python scripts/prepare_deliveries.py resolver` y entregar esa carpeta
   a un tercer modelo solo si existen discrepancias.
6. Guardar `RESPUESTA_AI_R.json` y ejecutar
   `python scripts/integrate_reference.py finalize`.
7. Producir `OUTPUT_B1.json` y `OUTPUT_B2.json` con el contrato común; ejecutar
   `python scripts/evaluate_baselines.py` una sola vez contra la referencia sellada.

## Reproducción y controles

```powershell
python -m pytest tests -q
python scripts/prepare_deliveries.py ab
python scripts/freeze_revision_v1_3_1.py
```

`B0` es una regla léxica transparente. `B1` y `B2` son interfaces experimentales:
sus outputs deben conservar offsets, evidencia literal y una decisión automática
con abstención tipada. El runner rehúsa puntuar sin `REFERENCE_LOCK.json` válido,
verifica `baseline_id` y no selecciona el mejor sistema sobre la misma referencia.

Las puertas usan intervalos: GO requiere que el límite inferior alcance el corte;
STOP requiere que el límite superior quede bajo el corte. Los cortes son objetivos
exploratorios no calibrados. El desglose por origen de referencia es diagnóstico,
no evidencia causal de sesgo compartido.

## Claims permitidos

- La futura referencia será `provisional_multi_ai_reference`.
- El acuerdo IA-IA sirve como señal rápida de viabilidad y diagnóstico.
- Ningún resultado de este paquete equivale a validación humana ni gold definitivo.
- L1-L4 siguen bloqueadas hasta que L0 pase sus puertas preinscritas.

Los textos, claves, respuestas y resultados provisionales viven en
`_local_no_versionar/`, excluido por Git. `MANIFEST.json` cubre solo artefactos
públicos reproducibles y `EXPERIMENT_LOCK.json` registra el estado de activación.

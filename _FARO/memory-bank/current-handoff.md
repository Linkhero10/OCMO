# Handoff — OCMO

**Para quien llegue sin contexto.**

La v1.2 está cerrada y sellada, pero no debe ejecutarse: la auditoría independiente
detectó dos defectos bloqueantes. Felipe aprobó una v1.3 IA-first basada en
`evento_narrado`; la revisión v1.3.1 está implementada y su muestra está sellada,
pero no adjudicada.

Antes de proponer cambios al codebook: está **congelado por hash**. Cualquier
modificación obliga a versión nueva y a muestra nueva. Si crees haber encontrado
un defecto, regístralo y repórtalo; no lo edites.

Antes de calcular nada: `python Trabajo/minipiloto_actos_2026_07_25/scripts/auditoria_final.py`
debe devolver 0.

Antes de continuar, leer
`_FARO/designs/OCMO_V1_3_1_ADDENDUM_PRE_ADJUDICACION_2026_07_26.md` y verificar
`EXPERIMENT_LOCK_V1_3_1.json`. Luego entregar por separado
`_local_no_versionar/ENTREGA_AI_A/` y
`ENTREGA_AI_B/` a modelos sin contexto. No abrir respuestas cruzadas. Después usar
`scripts/integrate_reference.py` y generar R solo para discrepancias. El runner de
baselines queda bloqueado hasta `REFERENCE_LOCK.json`.

Lo que este proyecto **no** puede afirmar hoy está en `ESTADO.md` §5. En
particular: la temporalidad del corpus no está identificada, y ningún resultado
del mini-piloto la resuelve.

# Handoff — OCMO

**Para quien llegue sin contexto.**

La v1.2 está cerrada y sellada, pero no debe ejecutarse: la auditoría independiente
detectó dos defectos bloqueantes. Felipe aprobó una v1.3 IA-first basada en
`evento_narrado`; está especificada, pero todavía no implementada.

Antes de proponer cambios al codebook: está **congelado por hash**. Cualquier
modificación obliga a versión nueva y a muestra nueva. Si crees haber encontrado
un defecto, regístralo y repórtalo; no lo edites.

Antes de calcular nada: `python Trabajo/minipiloto_actos_2026_07_25/scripts/auditoria_final.py`
debe devolver 0.

Antes de implementar v1.3, leer `_FARO/designs/OCMO_V1_3_PILOTO_RAPIDO_DISENO_2026_07_26.md`
y la auditoría bibliográfica. Preservar v1.2 por hash. Aplicar TDD a esquema,
alineación de IDs, paquetes ciegos e integración A-B-R.

Lo que este proyecto **no** puede afirmar hoy está en `ESTADO.md` §5. En
particular: la temporalidad del corpus no está identificada, y ningún resultado
del mini-piloto la resuelve.

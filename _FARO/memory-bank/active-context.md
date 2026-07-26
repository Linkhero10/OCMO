# Contexto activo — OCMO

**Estado: v1.2 histórica; v1.3.1 corregida antes de adjudicación, muestra sellada.**
Última actividad: 2026-07-26.

## En una pantalla

La auditoría independiente detectó una contradicción acto/no-acto y una alineación
de IDs incompleta. Felipe aprobó ampliar L0 a `evento_narrado` y ejecutar primero
un piloto rápido con dos IAs ciegas y una tercera resolución. El paquete TDD y las
entregas A/B están listos. **No hay adjudicaciones ni resultados v1.3.** La revisión
humana queda para después de demostrar utilidad. La revisión v1.3.1 corrige las
puertas intervalares, el alcance de STOP, la abstención tipada y el diagnóstico
por origen sin cambiar muestra, codebook ni paquetes A/B.

## Verificación de un vistazo

```bash
python Trabajo/minipiloto_actos_2026_07_25/scripts/auditoria_final.py    # 134 comprobaciones
```

## El bloqueo actual

La implementación corregida está completa y bloqueada antes de adjudicación.
Claude debe verificar la adenda; después deben ejecutarse A y B en tareas nuevas
sin contexto usando solo las entregas locales.
El segundo anotador humano dejó de bloquear el diagnóstico rápido, pero seguirá
siendo necesario antes de cualquier claim de fiabilidad humana.

## Riesgo residual declarado

1. La temporalidad del corpus **no está identificada** y ningún resultado del
   mini-piloto la arregla.
2. El estrato E5 (documentos sin nombre de proyecto) tiene solo 6 documentos y
   **puede quedar sin potencia**; si ocurre, la cláusula de G7 se declara *no
   evaluable*, nunca «superada».
3. Todo depende de las columnas `llm_*` sin auditar.
4. El acuerdo IA-IA será una referencia provisional y no valida el constructo.
5. No se compararán métricas con papers sobre corpus diferentes.

## Artefactos nuevos

- Diseño: `_FARO/designs/OCMO_V1_3_PILOTO_RAPIDO_DISENO_2026_07_26.md`.
- Literatura: `Auditoria/literatura_eventos_ocmo_2026_07_26/`.
- Auditoría independiente: `Auditoria/auditoria_independiente_gpt_2026_07_26/`.
- Implementación: `Trabajo/piloto_eventos_v1_3_2026_07_26/`.
- Prompts de lanzamiento y reparto: `_FARO/handoffs/OCMO_V1_3_PROMPTS_LANZAMIENTO_2026_07_26.md`.
- Explicador visual: `Productos/prototipo_visual_ocmo/index.html`. Es una
  simulación offline con datos ficticios; aclara qué haría L0-L4 y qué existe
  realmente, sin ejecutar el corpus.

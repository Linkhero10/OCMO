# Auditoría — OCMO

Contiene el estudio completo que produjo la arquitectura, con su historia de
errores y correcciones visible.

| Carpeta / archivo | Qué es | Estado |
|---|---|---|
| `tercera_generacion_2026_07_24/subagentes/` | Los siete informes especializados: fiscal adversarial, ontología, dos de arquitectura, diseño experimental y dos de literatura | `Exploratorio` a `Probable` según el informe |
| `tercera_generacion_2026_07_24/DESCRIPTIVOS_CORPUS_3742.md` | Estadísticos descriptivos completos del corpus, reproducibles | `Confirmado` |
| `tercera_generacion_2026_07_24/INFORME_TERCERA_GENERACION_2026_07_24.md` | Versión **histórica**, con sus errores originales | Histórico auditado |
| `tercera_generacion_2026_07_24/ADENDA_CORRECCIONES_2026_07_25.md` | Qué se retiró, por qué, y respuesta a la auditoría externa | `Confirmado` |
| `tercera_generacion_2026_07_24/scripts/` | Generadores de los descriptivos y del consolidado | Reproducible |
| `OCMO_V1_3_1_INTEGRATION_PATCH_2026_07_26.md` | Correccion post-adjudicacion del validador de correferencias y de opciones ausentes, sin alterar respuestas A/B | `Confirmado` |
| `OCMO_AI_R1_GEMINI_FLASH_REJECTION_2026_07_26.md` | Rechazo de una resolucion formalmente valida pero degenerada y preparacion contrabalanceada de R2 | `Confirmado` |
| `OCMO_AI_R2_GEMINI31_PRO_FORMAL_REVIEW_2026_07_26.md` | Validacion sustantiva inicial de R2 y deteccion de nueve terceras respuestas formalmente incompletas | `Pendiente de correccion formal` |
| `OCMO_PROVISIONAL_REFERENCE_R2_CLOSURE_2026_07_26.md` | Correccion formal verificada y cierre de la referencia provisional R2, con sus limites de origen | `Confirmado provisional IA` |
| `OCMO_BASELINE_DELIVERY_GATE_2026_07_26.md` | Puerta B0/B1/B2, declaracion B1 no ejecutable y correccion del contrato superior de B2 | `B2 listo` |
| `OCMO_B2_SCHEMA_COMPLETION_ADDENDUM_2026_07_26.md` | Completa antes de ejecutar B2 los campos de mencion exigidos por su esquema unico | `B2 listo final` |

## Por qué se conservan la versión histórica y la adenda

FARO prohíbe borrar historia. El informe consolidado es la versión de uso; la
histórica más la adenda son el **registro auditable** de qué se afirmó de más y
cómo se corrigió. Dos afirmaciones factuales propias fueron retiradas —una
supuesta pérdida irreversible de codificación y un recuento falso de duplicados—
y están documentadas como tales.

## Errores propios registrados, no ocultados

1. Pérdida de codificación U+FFFD: **retirada**, era un artefacto del terminal.
2. Duplicados de `content_hash`: **retirada**, el conteo sumaba nulos.
3. «ARI/NMI no están definidos»: **corregido** a falta de validez de constructo.
4. El argumento de las particiones presuponía dos particiones: **reparado como dilema**.
5. La suite de integración no detectaba un sabotaje del validador: **corregida**
   con el caso (ii-b), ventana desplazada con longitud correcta.

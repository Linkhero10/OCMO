# Fuentes — HEBRA

**Aquí no hay datos.** Esta zona documenta de qué se alimenta HEBRA y dónde vive
realmente cada insumo. FARO prohíbe copiar evidencia entre proyectos.

| Insumo | Dónde vive | Estado | Por qué no está aquí |
|---|---|---|---|
| Corpus de 3.742 noticias | `01_proyecto_universidad/01_bases_de_datos/03_refiltro_api_qwen_y_base_actual/06_base_actual_fusionada_3742_incluidas.csv` | Congelado | Es dato del proyecto matriz; el repositorio es público y son notas de prensa de terceros |
| Base candidata de 3.909 | `.../07_auditoria_y_base_candidata_qwen_2026_06_22.xlsx` — SHA-256 `61D2D01D…` | Congelado | Ídem. Contiene los negativos que el CSV de 3.742 ya no tiene |
| Embeddings canónicos | Proyecto matriz | Congelado | Peso; FARO prohíbe versionar modelos |
| Asignaciones BERTopic | Proyecto matriz | Congelado | Rasgo auxiliar, nunca verdad objetivo |

## Advertencia heredada sobre el corpus

`llm_include` y `llm_contentious_action_present` son **constantes** en el CSV de
3.742: el archivo es posterior a un filtro que eliminó los negativos. **La tasa
de falsos positivos del extractor no es estimable desde ese archivo.**

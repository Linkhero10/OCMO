# Fuentes — OCMO

**Aquí no hay datos ni copias.** OCMO se alimenta de tres cosas y ninguna vive en
esta zona.

| Insumo | Dónde vive | Estado | Por qué no está aquí |
|---|---|---|---|
| Corpus de 3.742 noticias | Proyecto matriz, `01_bases_de_datos/03_refiltro_api_qwen_y_base_actual/` | Congelado | Texto de prensa de terceros; el repositorio es público |
| Base candidata de 3.909 (con negativos) | Ídem, SHA-256 `61D2D01D…` | Congelado | Necesaria para la etapa 2: los negativos no están en el CSV filtrado |
| Auditoría de HEBRA y FTD | `../../HEBRA/Auditoria/cierre_metodologico_2026_07_23/` | `Confirmado` | FARO prohíbe duplicar evidencia entre proyectos: se referencia, no se copia |
| Registros institucionales externos (e-SEIA, SMA, Tribunales Ambientales, Diario Oficial) | No ingeridos todavía | `No evaluable` | Capa L3, aún no construida |

## Insumos locales generados, no versionados

`Trabajo/minipiloto_actos_2026_07_25/_local_no_versionar/` contiene los paquetes
con texto, la sal de cegamiento y el mapa privado. Se regeneran de forma
determinista con `scripts/generar_paquetes.py`. Sus hashes están declarados como
comentario en el manifiesto de sellado, para trazabilidad sin publicar contenido.

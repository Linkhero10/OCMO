# B1 — adaptador FTD para OCMO v1.3

**Estado:** interfaz congelada; ejecución pendiente de referencia sellada.

B1 no se presenta como FTD-Core ni modifica su configuración congelada. Reutiliza
su principio verificable: recuperación semántico-temporal de candidatos seguida de
evidencia tipificada y abstención. La unidad aquí es una mención, no un documento.

## Contrato

1. Las menciones candidatas se obtienen sin consultar la referencia.
2. Cada mención conserva `uid_documento`, offsets y evidencia literal.
3. Los candidatos de correferencia se recuperan por representación semántica y
   compatibilidad temporal; el ranking y la similitud se registran.
4. Un enlace requiere compatibilidad de tipo y al menos un referente procesual
   fuerte o evidencia textual equivalente. Tema o territorio solos no bastan.
5. La salida `OUTPUT_B1.json` usa `baseline_id: B1`, `items` conforme a
   `annotation.schema.json` y decisiones conforme a `baseline_output.schema.json`.
6. Un sidecar registra candidatos, enlaces aceptados, tiempo, memoria, versión de
   embeddings, seed y parámetros. Ningún umbral se calibra con la referencia v1.3.

## Embudo obligatorio

`par verdadero -> candidato -> enlace aceptado -> cadena correcta`.

Se reportan recall de candidatos, precisión de enlaces, contaminación y CoNLL F1.
Si no puede reconstruirse el entorno FTD por hash, B1 se declara `NOT_EXECUTABLE`;
no se sustituye silenciosamente por TF-IDF ni por otro embedding.

La abstención debe registrar una causa tipificada. Sus umbrales no se heredan de
FTD: se reporta la curva cobertura-riesgo y cualquier selección posterior exige
una muestra nueva.

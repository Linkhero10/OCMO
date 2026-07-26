# Auditoría de literatura para OCMO v1.3

**Fecha de búsqueda y verificación:** 2026-07-26
**Alcance:** event extraction, cross-document event coreference, relaciones entre eventos,
resumen centrado en eventos y object-centric process mining.
**Fuentes:** páginas primarias de ACL Anthology y preprints de autores en arXiv.

## 1. Resultado ejecutivo

La literatura respalda la descomposición de OCMO, pero no demuestra que el sistema completo sea
viable. Los componentes existen como tareas separadas; su composición conserva errores en
cascada y añade un problema de dominio, idioma y distancia temporal que los benchmarks
habituales no resuelven.

Los hallazgos que más condicionan el diseño son:

1. la anotación de correferencia interdocumental es costosa y los datasets siguen siendo
   pequeños o poco diversos;
2. modelos fuertes y LLM todavía fallan en relaciones ricas entre eventos;
3. extracción y correferencia deben evaluarse por separado porque los errores se propagan;
4. comparar todos los pares no escala y produce un desbalance extremo de negativos;
5. OCEL/OCED representa relaciones evento-objeto, pero no descubre por sí solo qué constituye
   un proceso ni resuelve la extracción desde prensa;
6. la síntesis narrativa solo es defendible después de resolver y trazar eventos entre fuentes.

## 2. Matriz de evidencia

| Fuente | Evidencia verificada | Limitación relevante | Consecuencia para OCMO |
|---|---|---|---|
| Zhao et al., NAACL 2025, RECB | La anotación CDEC es difícil de escalar; la decontextualización asistida por LLM aceleró anotación y modelos fuertes siguieron teniendo dificultades en el dataset más rico | inglés; el LLM participa en preparar contexto; no prueba independencia del gold | usar paquetes focalizados puede abaratar, pero conservar texto completo y registrar cualquier asistencia |
| Gong et al., EMNLP 2025, EventRelBench | 35K preguntas sobre correferencia, temporalidad, causalidad y supersub; LLM generales aún quedan cortos | benchmark de preguntas, no reconstrucción longitudinal desde prensa | no delegar todas las relaciones a un LLM ni usarlo como juez único |
| Wei et al., ACL Findings 2025, LegalCore | Corpus jurídico con enlaces largos; LLM abiertos y propietarios rinden significativamente peor que baseline supervisado | within-document jurídico, no prensa ni cross-document de años | modelo grande no equivale a correferencia fiable; mantener baseline no-LLM y gold separado |
| Gao et al., ACL Findings 2024, CLES | CDEE integra extracción, correferencia, normalización de entidades/roles y resolución entidad-rol; dataset de 20.059 documentos y 37.688 eventos, >70 % cross-document | dominio e idioma distintos; pipeline complejo | confirma que OCMO necesita componentes y métricas por etapa, no una salida única |
| Li et al., RepL4NLP 2025 | El pairwise documental es cuadrático y muy desbalanceado; retriever + cross-encoder mejora eficiencia | relaciones dentro de documento y benchmarks existentes | separar recall de candidatos de exactitud del enlace, como en FTD |
| Walden et al., XLLM 2025, SEAMuS | Extiende resumen centrado en eventos a múltiples fuentes con reanotación experta y evaluación humana | resume un evento ya especificado; no descubre procesos ni biografías | la narrativa es una capa posterior a coreferencia, no sustituto de ella |
| Berti et al., OCEL 2.0, 2024 | Estándar expresivo para eventos, objetos, cambios y relaciones cualificadas; JSON, XML y SQLite | formato e infraestructura, no ontología ni extractor | usarlo como contrato L1, nunca como evidencia de que OCMO funciona |
| Miri et al., OCPM2, 2025 | La extracción de OCED requiere metodología explícita; validación en sistemas educativos estructurados | datos administrativos, no texto periodístico | la transición de menciones a log debe ser experimento propio y puede fallar |
| Khayatbashi et al., Process Scopes, 2025 | Los límites de procesos pueden ser subjetivos y dependientes del contexto; propone scopes definidos por analistas | preprint; parte de OCED ya construido | L2 no puede presentarse como descubrimiento totalmente automático ni como partición verdadera única |

## 3. Fuentes y enlaces primarios

1. Zhao et al. (2025), *Beyond Benchmarks: Building a Richer Cross-Document Event Coreference
   Dataset with Decontextualization*. NAACL. DOI `10.18653/v1/2025.naacl-long.178`.
   https://aclanthology.org/2025.naacl-long.178/
2. Gong et al. (2025), *EventRelBench*. Findings of EMNLP.
   DOI `10.18653/v1/2025.findings-emnlp.482`.
   https://aclanthology.org/2025.findings-emnlp.482/
3. Wei et al. (2025), *LegalCore*. Findings of ACL.
   https://aclanthology.org/2025.findings-acl.1284/
4. Gao et al. (2024), *Harvesting Events from Multiple Sources*. Findings of ACL.
   https://aclanthology.org/2024.findings-acl.114/
5. Li et al. (2025), *Efficient Document-level Event Relation Extraction*.
   https://aclanthology.org/2025.repl4nlp-1.7/
6. Walden et al. (2025), *Cross-Document Event-Keyed Summarization*.
   https://aclanthology.org/2025.xllm-1.19/
7. Berti et al. (2024), *OCEL 2.0 Specification*.
   https://arxiv.org/abs/2403.01975
8. Miri et al. (2025), *OCPM2*.
   https://arxiv.org/abs/2503.10735
9. Khayatbashi et al. (2025), *Enriching Object-Centric Event Data with Process Scopes*.
   https://arxiv.org/abs/2508.18830

## 4. Claims permitidos

- OCMO combina tareas reconocibles de extracción, correferencia, normalización, relaciones y
  representación evento-objeto.
- El cambio a eventos/objetos es compatible con líneas actuales de NLP y process mining.
- Existe evidencia reciente de que correferencia y relaciones entre eventos siguen siendo
  difíciles incluso para modelos fuertes.
- La recuperación de candidatos es una etapa causal que debe medirse por separado.
- Una biografía narrativa necesita evidencia trazable y no puede validarse solo por fluidez.

## 5. Claims no permitidos

- OCMO es estado del arte.
- OCMO supera publicaciones anteriores sin evaluación en el mismo dataset y protocolo.
- OCEL descubre automáticamente procesos.
- Acuerdo IA-IA equivale a confiabilidad humana.
- Un LLM puede producir y validar su propio gold.
- Una métrica alta en correferencia prueba causalidad, proceso social o biografía correcta.

## 6. Vacíos relevantes

- No se verificó un benchmark equivalente en español chileno, prensa socioambiental y distancia
  temporal de años.
- Los trabajos consultados resuelven componentes, no la biografía longitudinal completa.
- Process mining parte normalmente de logs estructurados; OCMO debe construirlos desde texto
  sesgado por selección mediática.
- Los scopes múltiples mejoran representación, pero introducen decisiones analíticas que deben
  quedar trazadas y no presentarse como descubrimiento puro.

## 7. Traducción experimental

La literatura no autoriza construir L1-L4 de una vez. Autoriza un piloto escalonado:

1. medir menciones y tipos;
2. medir correferencia con namespaces alineados;
3. medir recall de candidatos antes del enlace;
4. comparar reglas, enlace semántico-temporal y LLM estructurado;
5. construir solo después un log evento-objeto mínimo;
6. evaluar la utilidad de una biografía contra una lista de hechos trazables.

## 8. Confianza de esta auditoría

**Alta** para metadatos y claims contenidos en abstracts primarios. **Media** para conclusiones
de diseño inferidas al trasladar resultados a prensa chilena. **No evaluada** para cifras
detalladas no inspeccionadas en tablas de los PDFs. Antes de una publicación, deben revisarse
los PDFs completos, código/datasets y licencias de cada baseline seleccionado.

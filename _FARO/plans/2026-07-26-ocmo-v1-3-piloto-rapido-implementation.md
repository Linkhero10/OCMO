# OCMO v1.3 Rapid Pilot Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Subagents are prohibited by the workspace instructions. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build, test, seal, and document a new OCMO v1.3 IA-first pilot that annotates `evento_narrado`, produces blind A/B/R packets, integrates a provisional multi-AI reference, and evaluates transparent baselines without modifying v1.2.

**Architecture:** v1.3 lives in a new self-contained directory. Pure Python modules own contracts, namespace alignment, metrics, integration, and baselines; orchestration scripts only read/write files. Human or AI adjudication is external to the code and enters through JSON validated against frozen contracts.

**Tech Stack:** Python 3, pandas, NumPy, SciPy, scikit-learn, pytest, JSON Schema-compatible validation implemented locally, SHA-256 manifests, Markdown FARO records.

---

## File Map

Create under `Trabajo/piloto_eventos_v1_3_2026_07_26/`:

| Path | Responsibility |
|---|---|
| `README.md` | state, reproduction, and allowed claims |
| `CODEBOOK_EVENTOS_V1_3.md` | operational ontology shown to adjudicators |
| `config/experiment.json` | seed, counts, gates, model-role policy |
| `schemas/annotation.schema.json` | frozen response contract |
| `schemas/resolution.schema.json` | resolver-only disagreement contract |
| `src/contracts.py` | validate rows and cross-row invariants |
| `src/alignment.py` | map B mention IDs and coreference links into A namespace |
| `src/metrics.py` | detection, alpha, dates, coreference, bootstrap, gates |
| `src/integration.py` | A/B agreement, disagreement sheet, R integration |
| `src/sampling.py` | select 15 unseen documents before rankings |
| `src/packets.py` | blind IDs, order, local/private and public/no-text packets |
| `src/baselines.py` | B0 rules and common evaluation interface for B1/B2 outputs |
| `scripts/build_pilot.py` | one-shot sample and packet builder |
| `scripts/integrate_reference.py` | validate A/B/R and seal provisional reference |
| `scripts/evaluate_baselines.py` | run B0 and score imported B1/B2 outputs |
| `prompts/PROMPT_AI_A.md` | blind annotation prompt A |
| `prompts/PROMPT_AI_B.md` | blind annotation prompt B |
| `prompts/PROMPT_AI_R.md` | disagreement-only resolver prompt |
| `tests/` | synthetic tests only; no real adjudications |
| `paquetes/` | versioned no-text schemas and prompt bundles |
| `_local_no_versionar/` | texts, salts, keys, answers, and real outputs |

Modify only current governance files: `START_HERE.md`, `ESTADO.md`, `_FARO/memory-bank/*`, `_FARO/repo_index/*`. Do not edit `Trabajo/minipiloto_actos_2026_07_25/`.

### Task 1: Scaffold and annotation contract

**Files:**
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/src/contracts.py`
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/tests/test_contracts.py`
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/schemas/annotation.schema.json`
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/config/experiment.json`

- [ ] **Step 1: Write failing tests for type/class coherence**

```python
def test_non_act_rejects_act_class(valid_row):
    valid_row.update(tipo_mencion="estado_o_consecuencia",
                     clase_de_acto="accion_colectiva")
    assert "clase_de_acto_debe_estar_vacia" in validate_row(valid_row)

def test_act_requires_act_class(valid_row):
    valid_row.update(tipo_mencion="acto_contencioso", clase_de_acto="")
    assert "clase_de_acto_requerida" in validate_row(valid_row)

def test_sin_evento_cannot_have_span(valid_row):
    valid_row.update(tipo_mencion="SIN_EVENTO", span_textual="hubo una marcha")
    assert "sin_evento_con_span" in validate_row(valid_row)
```

- [ ] **Step 2: Verify RED**

Run: `python -m pytest Trabajo/piloto_eventos_v1_3_2026_07_26/tests/test_contracts.py -q`

Expected: collection error because `src.contracts` does not exist.

- [ ] **Step 3: Implement minimal contract**

```python
TIPOS = {"acto_contencioso", "evento_del_mundo", "estado_o_consecuencia",
         "discurso_contexto", "INDECIDIBLE", "SIN_EVENTO"}

def validate_row(row):
    errors = []
    tipo = row.get("tipo_mencion", "")
    clase = row.get("clase_de_acto", "")
    span = row.get("span_textual", "")
    if tipo not in TIPOS:
        errors.append("tipo_mencion_invalido")
    if tipo == "acto_contencioso" and not clase:
        errors.append("clase_de_acto_requerida")
    if tipo != "acto_contencioso" and clase:
        errors.append("clase_de_acto_debe_estar_vacia")
    if tipo == "SIN_EVENTO" and span:
        errors.append("sin_evento_con_span")
    return errors
```

- [ ] **Step 4: Add document-level invariants**

Test that each document has either one `SIN_EVENTO` row or one-or-more spans, never both; mention IDs are unique; offsets reproduce text exactly; coreference IDs exist and are symmetric.

- [ ] **Step 5: Verify GREEN and commit**

Run: `python -m pytest Trabajo/piloto_eventos_v1_3_2026_07_26/tests/test_contracts.py -q`

Expected: all tests pass.

Commit: `test: define OCMO v1.3 annotation contract`

### Task 2: Namespace alignment for A/B

**Files:**
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/src/alignment.py`
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/tests/test_alignment.py`

- [ ] **Step 1: Write failing tests with disjoint namespaces**

```python
def test_translate_b_to_a_rewrites_mentions_and_links():
    b_rows = [{"uid_documento": "B-D1", "mencion_id": "B-D1-M01",
               "correferencia_con": ["B-D2-M01"]},
              {"uid_documento": "B-D2", "mencion_id": "B-D2-M01",
               "correferencia_con": ["B-D1-M01"]}]
    doc_map = {"B-D1": "A-D9", "B-D2": "A-D4"}
    mention_map = {"B-D1-M01": "A-D9-M03", "B-D2-M01": "A-D4-M02"}
    translated = translate_rows(b_rows, doc_map, mention_map)
    assert translated[0]["mencion_id"] == "A-D9-M03"
    assert translated[0]["correferencia_con"] == ["A-D4-M02"]
```

- [ ] **Step 2: Verify RED**

Expected: import failure for `translate_rows`.

- [ ] **Step 3: Implement translation and bijection guards**

```python
def require_bijection(mapping, name):
    if len(mapping) != len(set(mapping.values())):
        raise ValueError(f"{name}_no_biyectivo")

def translate_rows(rows, doc_map, mention_map):
    require_bijection(doc_map, "doc_map")
    require_bijection(mention_map, "mention_map")
    out = []
    for source in rows:
        row = dict(source)
        row["uid_documento"] = doc_map[row["uid_documento"]]
        row["mencion_id"] = mention_map[row["mencion_id"]]
        row["correferencia_con"] = [mention_map[x]
                                     for x in row.get("correferencia_con", [])]
        out.append(row)
    return out
```

- [ ] **Step 4: Test missing IDs, collisions, unmatched mentions, and links**

Expected: deterministic `ValueError` codes; no silent drops.

- [ ] **Step 5: Verify GREEN and commit**

Commit: `fix: institutionalize blind namespace alignment`

### Task 3: Select and freeze a new 15-document sample

**Files:**
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/src/sampling.py`
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/src/packets.py`
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/tests/test_sampling_packets.py`
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/scripts/build_pilot.py`

- [ ] **Step 1: Write failing synthetic selection tests**

```python
def test_selection_is_15_balanced_and_excludes_v12():
    selected = select_documents(frame_fixture(), excluded_ids={1, 2, 3}, seed=20260726)
    assert len(selected) == 15
    assert selected.groupby("caso").size().to_dict() == {
        "DOMINGA": 5, "BOCAMINA": 5, "QUINTERO": 5}
    assert not set(selected.id) & {1, 2, 3}

def test_packets_contain_same_text_but_disjoint_ids():
    a, b, key = build_blind_packets(selected_fixture(), "salt-a", "salt-b")
    assert set(a.uid_documento).isdisjoint(set(b.uid_documento))
    assert sorted(a.text_sha256) == sorted(b.text_sha256)
    assert len(key) == 15
```

- [ ] **Step 2: Verify RED, then implement deterministic selection**

Selection must load v1.2 private map when available and also exclude documents by text SHA-256,
so a changed numeric ID cannot leak an old document into v1.3.

- [ ] **Step 3: Implement packet generation**

Full text goes only to `_local_no_versionar`; versioned packets contain opaque IDs, order,
document hash, and literal `(texto no versionado)`.

- [ ] **Step 4: Run synthetic tests**

Expected: all tests pass without opening the real corpus.

- [ ] **Step 5: Run builder once on the canonical corpus and seal sample**

Run: `python Trabajo/piloto_eventos_v1_3_2026_07_26/scripts/build_pilot.py`

Expected: 15 documents, 5 per case, zero overlap by ID/hash with v1.2, A/B IDs disjoint, private key excluded by Git.

- [ ] **Step 6: Commit versionable sample metadata and code**

Commit: `feat: freeze OCMO v1.3 blind sample`

### Task 4: Create blind prompts and response guards

**Files:**
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/CODEBOOK_EVENTOS_V1_3.md`
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/prompts/PROMPT_AI_A.md`
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/prompts/PROMPT_AI_B.md`
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/prompts/PROMPT_AI_R.md`
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/tests/test_prompts.py`

- [ ] **Step 1: Write failing prompt-isolation tests**

```python
FORBIDDEN = ["OCMO", "FTD", "HEBRA", "GO", "STOP", "hipotesis",
             "resultado esperado", "baseline"]

def test_a_b_prompts_do_not_reveal_system():
    for path in [PROMPT_A, PROMPT_B]:
        text = path.read_text(encoding="utf-8").lower()
        assert not [term for term in FORBIDDEN if term.lower() in text]

def test_resolver_prompt_requires_only_disagreements():
    assert "solo los casos incluidos" in PROMPT_R.read_text(encoding="utf-8").lower()
```

- [ ] **Step 2: Verify RED because prompts do not exist**

- [ ] **Step 3: Write identical A/B instructions except filenames and IDs**

Require JSON only, exact offsets, full evidence, confidence, and explicit abstention. Prohibit web,
other prompts, other responses, architecture inference, and free-text summaries.

- [ ] **Step 4: Write R instructions**

R receives anonymized `opcion_1`, `opcion_2`, their evidence, and full text. It selects one,
constructs a third supported answer, or emits `indeterminado`; it cannot change A-B agreements.

- [ ] **Step 5: Verify GREEN and commit**

Commit: `docs: freeze blind adjudication prompts`

### Task 5: Integrate A/B and build resolver sheet

**Files:**
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/src/integration.py`
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/tests/test_integration.py`
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/scripts/integrate_reference.py`

- [ ] **Step 1: Write failing tests for agreement and disagreement isolation**

```python
def test_resolver_sheet_contains_only_disagreements():
    sheet = build_resolver_sheet(a_fixture(), b_fixture_aligned())
    assert [x["case_id"] for x in sheet] == ["D2-M01"]

def test_resolver_cannot_overwrite_agreement():
    with pytest.raises(ValueError, match="resolver_fuera_de_discrepancias"):
        integrate_reference(a_fixture(), b_fixture_aligned(),
                            [{"case_id": "D1-M01", "decision": "otra"}])
```

- [ ] **Step 2: Verify RED**

- [ ] **Step 3: Implement mention matching and field-wise disagreements**

Span matching uses Hungarian assignment at >=50% of the shorter span. Unmatched mentions become
explicit detection disagreements. Coreference is compared only after B->A namespace translation.

- [ ] **Step 4: Implement provisional reference integration**

Agreements pass through; discrepancies require R or remain `indeterminado`. Store A, B, R,
decision rule, and evidence separately. Never close transitively across process-membership labels.

- [ ] **Step 5: Verify GREEN and commit**

Commit: `feat: integrate provisional multi-AI reference`

### Task 6: Metrics, confidence intervals, and gates

**Files:**
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/src/metrics.py`
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/tests/test_metrics_gates.py`

- [ ] **Step 1: Write failing boundary tests**

```python
@pytest.mark.parametrize("value,expected", [
    (0.75, "GO"), (0.7499, "INTERMEDIATE"), (0.60, "INTERMEDIATE"),
    (0.5999, "STOP")])
def test_detection_gate_boundaries(value, expected):
    assert classify_gate("detection_f1", value, n=15) == expected

def test_small_n_is_not_evaluable():
    assert classify_gate("coref_conll", 0.90, n=9) == "NOT_EVALUABLE"
```

- [ ] **Step 2: Verify RED**

- [ ] **Step 3: Implement metrics and deterministic document bootstrap**

Use seed `20260726`, 2,000 bootstrap replicates, and document as resampling unit. Report primary
analysis excluding indeterminate and sensitivity treating indeterminate as error.

- [ ] **Step 4: Implement global decision without compensation**

Detection/type STOP => global STOP. Coreference STOP => OCMO NO-GO, even if extraction survives.
Only one `REVISE_ONCE` is allowed by the experiment state file.

- [ ] **Step 5: Verify GREEN and commit**

Commit: `feat: predefine OCMO v1.3 gates`

### Task 7: Baseline interface and B0 rules

**Files:**
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/src/baselines.py`
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/tests/test_baselines.py`
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/scripts/evaluate_baselines.py`

- [ ] **Step 1: Write failing tests for common output contract**

```python
def test_baseline_requires_offsets_and_evidence():
    bad = [{"uid_documento": "A1", "tipo_mencion": "acto_contencioso"}]
    assert validate_baseline_output(bad) == ["fila_0_sin_offsets",
                                             "fila_0_sin_evidencia"]

def test_reference_must_be_locked_before_scoring(tmp_path):
    with pytest.raises(RuntimeError, match="reference_not_locked"):
        score_baseline([], tmp_path / "missing-lock.json")
```

- [ ] **Step 2: Verify RED**

- [ ] **Step 3: Implement B0**

B0 extracts transparent candidate spans from a frozen Spanish verb/action lexicon, date regexes,
and exact strong referents. It does not perform cross-document merging without an exact normalized
referent plus compatible date/type.

- [ ] **Step 4: Implement import adapters for B1 and B2**

B1 and B2 must emit the same annotation schema. The evaluator validates offsets and never calls
an API. Prompts/model execution remain external and auditable.

- [ ] **Step 5: Implement funnel metrics**

For every true coreference pair record candidate presence, link decision, and final co-clustering.
Report recall, precision, contamination, runtime, and memory by baseline.

- [ ] **Step 6: Verify GREEN and commit**

Commit: `feat: add traceable OCMO baselines`

### Task 8: Freeze manifests, FARO, and reproduction README

**Files:**
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/README.md`
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/MANIFEST.json`
- Create: `Trabajo/piloto_eventos_v1_3_2026_07_26/EXPERIMENT_LOCK.json`
- Modify: `START_HERE.md`
- Modify: `ESTADO.md`
- Modify: `_FARO/memory-bank/active-context.md`
- Modify: `_FARO/memory-bank/current-handoff.md`
- Modify: `_FARO/memory-bank/next-actions.md`
- Modify: `_FARO/memory-bank/decisions.jsonl`
- Modify: `_FARO/repo_index/artifact_map.yaml`
- Modify: `_FARO/repo_index/pipeline_dag.yaml`

- [ ] **Step 1: Write failing manifest tests**

Test that every versioned artifact is listed with SHA-256, v1.2 tree hash is unchanged, private
paths are absent from Git, and flags are initially:

```json
{
  "adjudications_executed": false,
  "reference_locked": false,
  "baselines_executed": false,
  "human_validation_claimed": false
}
```

- [ ] **Step 2: Verify RED, then generate manifest and lock**

The lock records corpus hash, sample hash, config hash, prompt hashes, code commit, and expected
response filenames. It does not contain salts, original IDs, titles, or article text.

- [ ] **Step 3: Run complete synthetic suite**

Run: `python -m pytest Trabajo/piloto_eventos_v1_3_2026_07_26/tests -q`

Expected: all tests pass; no real adjudication is opened or scored.

- [ ] **Step 4: Run v1.2 regression audit**

Run: `python Trabajo/minipiloto_actos_2026_07_25/scripts/auditoria_final.py`

Expected: 134 checks, zero failures, tree content unchanged from commit `1729e84`.

- [ ] **Step 5: Commit governance package**

Commit: `docs: seal OCMO v1.3 adjudication package`

### Task 9: External execution handoff

**Files:**
- Produced externally: `_local_no_versionar/RESPUESTA_AI_A.json`
- Produced externally: `_local_no_versionar/RESPUESTA_AI_B.json`
- Produced after A/B: `_local_no_versionar/DISCREPANCIAS_AI_R.json`
- Produced externally: `_local_no_versionar/RESPUESTA_AI_R.json`

- [ ] **Step 1: Give A packet to a fresh GPT task**

Preferred declared model: GPT-5.5 if available. It reads only `PROMPT_AI_A.md`, codebook, schema,
and local A packet. It must return JSON only.

- [ ] **Step 2: Give B packet to a fresh Claude task**

Use a Claude family different from A. It reads only B equivalents and returns JSON only.

- [ ] **Step 3: Validate A/B before opening together**

Run contract validation independently, hash each valid response, then generate resolver sheet.

- [ ] **Step 4: Give R packet to Gemini or Qwen**

R must be a model family not used for B2 extraction. It sees only disagreement cases.

- [ ] **Step 5: Integrate and decide**

Seal the provisional reference, execute B0/B1/B2 once, apply gates, and publish negative results.
Felipe review remains optional; unresolved items stay indeterminate.

## Plan Self-Review

- Spec coverage: all twelve design sections map to Tasks 1-9.
- Isolation: v1.2 is read-only and regression-checked.
- Circularity: A/B/R freeze precedes B2 execution.
- Independence: no current-context agent adjudicates A/B/R.
- Falsability: explicit component STOP and one-revision maximum.
- Placeholder scan: no TBD/TODO or undefined implementation requirement remains.
- Type consistency: `tipo_mencion`, `clase_de_acto`, `correferencia_con`, and namespace maps use the same names throughout.

import pandas as pd, numpy as np, re, unicodedata, io, sys

P = r'D:/Analisis conflictos/01_proyecto_universidad/01_bases_de_datos/03_refiltro_api_qwen_y_base_actual/06_base_actual_fusionada_3742_incluidas.csv'
df = pd.read_csv(P, low_memory=False)
out = io.StringIO()
def w(*a):
    print(*a, file=out)

def fixmoji(s):
    """Intenta reparar doble codificacion; U+FFFD es irreparable."""
    if not isinstance(s, str): return s
    try:
        return s.encode('latin-1').decode('utf-8')
    except Exception:
        return s

df['anio'] = pd.to_numeric(df['fecha_iso'].astype(str).str.slice(0, 4), errors='coerce')
df['mes']  = df['fecha_iso'].astype(str).str.slice(0, 7)

w('# Estadísticos descriptivos — base 3.742')
w()
w(f'Filas: {len(df)}   Columnas: {df.shape[1]}')
w(f'Archivo: `06_base_actual_fusionada_3742_incluidas.csv`')
w()

# ---------- 1. TEMPORAL ----------
w('## 1. Distribución temporal')
w()
vc = df['anio'].value_counts().sort_index()
w('| Año | n | % | % acum |')
w('|---:|---:|---:|---:|')
cum = 0
for y, n in vc.items():
    cum += n
    w(f'| {int(y)} | {n} | {100*n/len(df):.1f} | {100*cum/len(df):.1f} |')
w(f'| sin fecha | {int(df["anio"].isna().sum())} | | |')
w()
w(f'- Mediana del año: **{int(df["anio"].median())}**')
w(f'- Rango intercuartílico: {int(df["anio"].quantile(.25))}–{int(df["anio"].quantile(.75))}')
w(f'- Anterior a 2018: **{int((df["anio"]<2018).sum())} ({100*(df["anio"]<2018).mean():.1f} %)**')
w(f'- 2022 en adelante: **{int((df["anio"]>=2022).sum())} ({100*(df["anio"]>=2022).mean():.1f} %)**')
w()

# meses vacíos
m = df['mes'][df['anio'].notna()].value_counts()
rng = pd.period_range('2011-01', '2026-12', freq='M').astype(str)
vacios = [x for x in rng if x not in m.index]
w(f'- Meses sin ningún documento entre 2011-01 y 2026-12: **{len(vacios)} de {len(rng)}**')
if vacios:
    w(f'  - Últimos meses vacíos: {", ".join(vacios[-12:])}')
w()

# ---------- 2. MEDIOS ----------
w('## 2. Medios')
w()
dom = df['dominio_fuente'].astype(str).str.lower().str.strip()
dom = dom.replace({'nan': None})
w(f'- Dominios distintos: **{dom.nunique()}**')
w(f'- Sin dominio registrado: **{int(dom.isna().sum())} ({100*dom.isna().mean():.1f} %)**')
known = dom.dropna()
w(f'- Concentración entre los identificados: top-3 = {100*known.value_counts().head(3).sum()/len(known):.1f} %, '
  f'top-10 = {100*known.value_counts().head(10).sum()/len(known):.1f} %, '
  f'top-20 = {100*known.value_counts().head(20).sum()/len(known):.1f} %')
hh = ((known.value_counts()/len(known))**2).sum()
w(f'- Índice Herfindahl sobre medios identificados: **{hh:.4f}** (equivalente a ~{1/hh:.0f} medios efectivos)')
w()
w('| Medio | n | % de identificados |')
w('|---|---:|---:|')
for k, n in known.value_counts().head(15).items():
    w(f'| {k} | {n} | {100*n/len(known):.1f} |')
w()

# medios activos por año  -> ¿el crecimiento es de composición o de intensidad?
w('### 2.1 ¿El crecimiento del corpus es más medios o más notas por medio?')
w()
sub = df[df['anio'].notna() & dom.notna()].copy()
sub['dom'] = dom[sub.index]
g = sub.groupby('anio').agg(docs=('dom', 'size'), medios=('dom', 'nunique'))
g['docs_por_medio'] = (g['docs']/g['medios']).round(2)
w('| Año | docs | medios distintos | docs/medio |')
w('|---:|---:|---:|---:|')
for y, r in g.iterrows():
    if y >= 2011:
        w(f'| {int(y)} | {int(r["docs"])} | {int(r["medios"])} | {r["docs_por_medio"]} |')
w()

# ---------- 3. LINK ROT / RECUPERACION ----------
w('## 3. Señales del proceso de recuperación (test de sesgo del instrumento)')
w()
for col in ['Metodo_Resolucion', 'Estado_Procesamiento', 'Error_Tipo', 'HTTP_Status', 'periodo_scraping', 'source_run', 'status']:
    if col in df.columns:
        vc2 = df[col].astype(str).value_counts().head(6)
        w(f'**{col}** — {df[col].notna().sum()} no nulos, {df[col].nunique()} valores distintos')
        for k, n in vc2.items():
            w(f'  - `{k}`: {n}')
        w()

# tasa de contenido vacio/corto por año  -> proxy de link rot
df['len_txt'] = df['contenido_completo'].astype(str).str.len()
df['corto'] = df['len_txt'] < 500
w('### 3.1 Calidad del texto recuperado por tramo (proxy de link rot)')
w()
df['tramo'] = pd.cut(df['anio'], [1999, 2011, 2015, 2018, 2021, 2024, 2027],
                     labels=['2000-2011', '2012-2015', '2016-2018', '2019-2021', '2022-2024', '2025-2026'])
t = df.groupby('tramo', observed=True).agg(
    n=('len_txt', 'size'),
    mediana_chars=('len_txt', 'median'),
    pct_corto=('corto', 'mean'),
    pct_sin_dominio=('dominio_fuente', lambda s: s.isna().mean()))
t['pct_corto'] = (100*t['pct_corto']).round(1)
t['pct_sin_dominio'] = (100*t['pct_sin_dominio']).round(1)
w(t.to_markdown())
w()

# ---------- 4. TEXTO ----------
w('## 4. Texto')
w()
L = df['len_txt']
w(f'- Longitud de `contenido_completo`: mín {L.min()}, p25 {int(L.quantile(.25))}, mediana {int(L.median())}, '
  f'p75 {int(L.quantile(.75))}, p95 {int(L.quantile(.95))}, máx {L.max()}')
w(f'- Documentos con <300 caracteres: {int((L<300).sum())} ({100*(L<300).mean():.1f} %)')
w(f'- Documentos exactamente en 32.767 (tope de celda Excel): **{int((L==32767).sum())}**')
tn = df['titulo'].astype(str).str.lower().str.replace(r'[^a-z0-9 ]', ' ', regex=True).str.replace(r'\s+', ' ', regex=True).str.strip()
w(f'- Títulos normalizados únicos: {tn.nunique()} → **{len(df)-tn.nunique()} duplicados de título**')
for hc in ['content_hash', 'Hash_Contenido']:
    s = df[hc]
    nn = int(s.notna().sum())
    un = int(s.dropna().nunique())
    w(f'- `{hc}`: no nulos **{nn}**, únicos entre no nulos **{un}**, '
      f'**duplicados reales {nn-un}**, nulos {len(df)-nn}')
w('  (nota: contar los nulos como un valor repetido produce una cifra de duplicación falsa; '
  'la duplicación real del corpus se mide por título normalizado)')
w()
# corrupcion de codificacion
w('### 4.1 Corrupción de codificación')
w()
w('| Columna | U+FFFD (pérdida irreversible) | `Ã` (doble codificación, reparable) |')
w('|---|---:|---:|')
for c in ['contenido_completo', 'titulo', 'llm_summary', 'llm_project_name', 'llm_contentious_action_type',
          'llm_main_conflict_place_name', 'llm_demandant_actor_name', 'llm_demanded_actor_name']:
    s = df[c].astype(str)
    a = s.str.contains('\ufffd', regex=False).sum()
    b = s.str.contains('\u00c3', regex=False).sum()
    w(f'| `{c}` | {a} ({100*a/len(df):.1f} %) | {b} |')
w()

# ---------- 5. COBERTURA DE CAMPOS ----------
w('## 5. Cobertura de los campos extraídos por LLM')
w()
def cov(c):
    s = df[c].astype(str).str.strip().str.lower()
    bad = s.isin(['', 'nan', 'none', 'n/a', 'null', 'no aplica', 'no identificado', 'no especificado'])
    return 100*(~bad).mean()
w('| Campo | Cobertura | Valores distintos |')
w('|---|---:|---:|')
for c in ['llm_include', 'llm_contentious_action_present', 'llm_contentious_action_type', 'llm_conflict_type',
          'llm_sectors', 'llm_transition_link_type', 'llm_project_name', 'llm_main_conflict_place_name',
          'llm_main_conflict_place_type', 'llm_main_conflict_place_role', 'llm_demandant_actor_name',
          'llm_demandant_actor_type', 'llm_demanded_actor_name', 'llm_demanded_actor_type',
          'geo_comuna', 'geo_provincia', 'geo_region', 'llm_confidence']:
    if c in df.columns:
        w(f'| `{c}` | {cov(c):.1f} % | {df[c].nunique()} |')
w()
if 'llm_requires_manual_review' in df.columns:
    w(f'- `llm_requires_manual_review` = True: {int((df["llm_requires_manual_review"].astype(str).str.lower()=="true").sum())}')
if 'llm_confidence' in df.columns:
    cc = pd.to_numeric(df['llm_confidence'], errors='coerce')
    if cc.notna().any():
        w(f'- `llm_confidence`: mediana {cc.median():.2f}, p10 {cc.quantile(.1):.2f}, mín {cc.min():.2f}')
    else:
        w(f'- `llm_confidence` (categórica): {df["llm_confidence"].astype(str).value_counts().head(5).to_dict()}')
w()

# ---------- 6. ACCION CONTENCIOSA ----------
w('## 6. Acción contenciosa, conflicto y sectores')
w()
raw = df['llm_contentious_action_type']
acc = raw.map(fixmoji).astype(str).str.strip().str.lower()
w('**`llm_contentious_action_type` no es una variable categórica.** Escalera de recuentos, '
 'explicitada para que las tres cifras que circulan sean reconciliables:')
w()
w('| Nivel de normalización | Valores distintos |')
w('|---|---:|')
w(f'| A. Crudo, cadena exacta, sensible a mayúsculas | **{raw.nunique()}** |')
w(f'| B. + `astype(str)` (no cambia: hay {int(raw.isna().sum())} nulos) | {raw.astype(str).nunique()} |')
w(f'| C. + `strip` + `lower` | **{raw.astype(str).str.strip().str.lower().nunique()}** |')
w(f'| D. + reparación de doble codificación | **{acc.nunique()}** |')
w()
w(f'- Valores que aparecen **una sola vez**: {int((acc.value_counts()==1).sum())} '
  f'({100*(acc.value_counts()==1).mean():.1f} % de los valores)')
w(f'- Palabras por valor: mediana {acc.str.split().str.len().median():.0f}, máximo {int(acc.str.split().str.len().max())}')
_multi = acc.str.contains(r',|;|/|\||\sy\s|\se\s', regex=True, na=False)
w(f'- **Celdas multivaluadas** (contienen coma, punto y coma, barra, pipe, «y» o «e»): '
  f'**{int(_multi.sum())} ({100*_multi.mean():.1f} % del corpus)**')
_atoms = set()
for v in acc:
    for a in re.split(r',|;|/|\||\sy\s|\se\s', v):
        a = a.strip()
        if a and a != 'nan': _atoms.add(a)
w(f'- Átomos distintos al descomponer las celdas multivaluadas: **{len(_atoms)}**')
w(f'- Ejemplos de celda multivaluada: ' + '; '.join(
    f'«{x}»' for x in acc[_multi].drop_duplicates().head(3)))
w()
w('**[INF]** Un campo con >1.800 valores libres, del que más de un tercio de las celdas '
  'contiene varias acciones a la vez, no es una categoría: es una lista comprimida en un '
  'string. Es evidencia interna del corpus de que la relación documento→acto es de muchos a '
  'muchos, y de que el esquema de una fila por documento no puede representarla.')
w()
w('La tabla siguiente muestra los valores más frecuentes; nótese que la categoría modal cubre '
  'menos del 5 % del corpus.')
w()
w('| Tipo de acción | n | % |')
w('|---|---:|---:|')
for k, n in acc.value_counts().head(20).items():
    w(f'| {k} | {n} | {100*n/len(df):.1f} |')
w()
if 'llm_contentious_action_present' in df.columns:
    w('**`llm_contentious_action_present`:** ' + str(df['llm_contentious_action_present'].astype(str).value_counts().to_dict()))
    w()
ct = df['llm_conflict_type'].map(fixmoji).astype(str).str.strip().str.lower()
w(f'Categorías distintas de `llm_conflict_type`: **{ct.nunique()}**')
w()
w('| Tipo de conflicto | n |')
w('|---|---:|')
for k, n in ct.value_counts().head(15).items():
    w(f'| {k} | {n} |')
w()

# ---------- 7. ACTORES ----------
w('## 7. Actores')
w()
for col, lab in [('llm_demandant_actor_type', 'demandante'), ('llm_demanded_actor_type', 'demandado')]:
    s = df[col].map(fixmoji).astype(str).str.strip().str.lower()
    w(f'**Tipo de actor {lab}** ({s.nunique()} categorías)')
    w()
    w('| Tipo | n | % |')
    w('|---|---:|---:|')
    for k, n in s.value_counts().head(10).items():
        w(f'| {k} | {n} | {100*n/len(df):.1f} |')
    w()

def norm(x):
    if pd.isna(x): return ''
    s = str(x).strip().lower()
    if s in ('nan', 'none', '', 'n/a'): return ''
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    s = re.sub(r'[^a-z0-9 ]', ' ', s); s = re.sub(r'\s+', ' ', s).strip()
    return s

for col, lab in [('llm_demandant_actor_name', 'demandante'), ('llm_demanded_actor_name', 'demandado')]:
    s = df[col].map(norm)
    s = s[s != '']
    w(f'**Nombres de actor {lab}:** {s.nunique()} strings distintos sobre {len(s)} no vacíos '
      f'(razón {len(s)/max(s.nunique(),1):.2f} docs por nombre)')
    top = s.value_counts().head(10)
    w('  - Top: ' + '; '.join(f'{k} ({n})' for k, n in top.items()))
    w()

# concentracion del Estado como demandado
ddo = df['llm_demanded_actor_type'].map(fixmoji).astype(str).str.lower()
est = ddo.str.contains('estat|estado|institu|public|gobierno|ministerio|municip', regex=True, na=False)
w(f'- Documentos cuyo **actor demandado es de tipo estatal/institucional**: **{int(est.sum())} ({100*est.mean():.1f} %)**')
w('  (relevante: si el Estado es demandado universal, la díada contenciosa genera un hub y componentes gigantes)')
w()

# ---------- 8. TERRITORIO ----------
w('## 8. Territorio')
w()
pt = df['llm_main_conflict_place_type'].astype(str).str.strip().str.lower()
w('| Tipo de lugar | n | % |')
w('|---|---:|---:|')
for k, n in pt.value_counts().head(15).items():
    w(f'| {k} | {n} | {100*n/len(df):.1f} |')
w()
for c in ['geo_region', 'geo_provincia', 'geo_comuna']:
    s = df[c].map(fixmoji).astype(str).str.strip()
    s = s[~s.str.lower().isin(['nan', '', 'none'])]
    w(f'- `{c}`: {s.nunique()} valores distintos, cobertura {100*len(s)/len(df):.1f} %')
w()
reg = df['geo_region'].map(fixmoji).astype(str).str.strip()
reg = reg[~reg.str.lower().isin(['nan', '', 'none'])]
w('| Región | n | % |')
w('|---|---:|---:|')
for k, n in reg.value_counts().head(12).items():
    w(f'| {k} | {n} | {100*n/len(df):.1f} |')
w()
if 'geo_confidence' in df.columns:
    gc = pd.to_numeric(df['geo_confidence'], errors='coerce')
    if gc.notna().any():
        w(f'- `geo_confidence`: mediana {gc.median():.2f}, p10 {gc.quantile(.1):.2f}')
    w(f'- `geo_method`: {df["geo_method"].astype(str).value_counts().head(5).to_dict()}')
w()

# ---------- 9. PROYECTO ----------
w('## 9. Nombre de proyecto: la clave de identidad')
w()
df['pk'] = df['llm_project_name'].map(norm)
subp = df[df['pk'] != '']
sz = subp.groupby('pk').size().sort_values(ascending=False)
w(f'- Cobertura: **{100*(df["pk"]!="").mean():.1f} %** ({len(subp)} documentos)')
w(f'- Claves distintas: **{len(sz)}**')
w(f'- Claves con un solo documento: **{int((sz==1).sum())} ({100*(sz==1).mean():.1f} % de las claves)**')
w(f'- Claves con ≥10 documentos: {int((sz>=10).sum())} (cubren {int(sz[sz>=10].sum())} docs, {100*sz[sz>=10].sum()/len(df):.1f} % del corpus)')
w(f'- Tamaño: mediana {sz.median():.0f}, media {sz.mean():.2f}, máx {sz.max()}')
gini = 1 - 2*np.sum(np.sort(sz.values).cumsum())/(len(sz)*sz.sum()) + 1/len(sz)
w(f'- Gini de la distribución de tamaños: **{gini:.3f}**')
w()
w('| Claves curadas | Docs con proyecto cubiertos | % del corpus completo |')
w('|---:|---:|---:|')
cs = sz.cumsum()
for k in [10, 25, 50, 100, 200, 400, 600, 1000, len(sz)]:
    if k <= len(sz):
        w(f'| {k} | {int(cs.iloc[k-1])} | {100*cs.iloc[k-1]/len(df):.1f} |')
w()
w('### 9.1 Cobertura del nombre de proyecto por tramo temporal')
w()
tt = df.groupby('tramo', observed=True).apply(
    lambda g: pd.Series({'n': len(g), 'con_proyecto_%': round(100*(g['pk'] != '').mean(), 1)}), include_groups=False)
w(tt.to_markdown())
w()

# ---------- 10. MISSINGNESS ESTRUCTURADA ----------
w('## 10. La ausencia de proyecto no es aleatoria')
w()
df['sinp'] = df['pk'] == ''
w(f'Documentos sin nombre de proyecto: **{int(df["sinp"].sum())} ({100*df["sinp"].mean():.1f} %)**')
w()
for col, lab in [('llm_main_conflict_place_type', 'Tipo de lugar'),
                 ('llm_contentious_action_type', 'Acción contenciosa'),
                 ('llm_conflict_type', 'Tipo de conflicto'),
                 ('llm_demandant_actor_type', 'Tipo de demandante')]:
    s = df[col].map(fixmoji).astype(str).str.strip().str.lower()
    t2 = df.assign(k=s).groupby('k')['sinp'].agg(['mean', 'size'])
    t2 = t2[t2['size'] >= 40].sort_values('mean', ascending=False)
    if len(t2) == 0: continue
    w(f'**{lab}** (categorías con n≥40, ordenadas por tasa de ausencia)')
    w()
    w('| Categoría | sin proyecto | n |')
    w('|---|---:|---:|')
    for k, r in t2.head(10).iterrows():
        w(f'| {k} | {100*r["mean"]:.1f} % | {int(r["size"])} |')
    w()

# chi2 de independencia
try:
    from scipy.stats import chi2_contingency
    tab = pd.crosstab(df['llm_main_conflict_place_type'].astype(str), df['sinp'])
    tab = tab[tab.sum(axis=1) >= 20]
    c2, p, dof, _ = chi2_contingency(tab)
    n = tab.values.sum()
    v = np.sqrt(c2/(n*(min(tab.shape)-1)))
    w(f'- Independencia entre tipo de lugar y ausencia de proyecto: χ²({dof}) = {c2:.1f}, p = {p:.2e}, V de Cramér = **{v:.3f}**')
    tab2 = pd.crosstab(df['llm_contentious_action_type'].astype(str), df['sinp'])
    tab2 = tab2[tab2.sum(axis=1) >= 20]
    c2b, pb, dofb, _ = chi2_contingency(tab2)
    vb = np.sqrt(c2b/(tab2.values.sum()*(min(tab2.shape)-1)))
    w(f'- Independencia entre acción contenciosa y ausencia de proyecto: χ²({dofb}) = {c2b:.1f}, p = {pb:.2e}, V de Cramér = **{vb:.3f}**')
except Exception as e:
    w(f'- (scipy no disponible: {e})')
w()

# ---------- 11. ANCLAJE INSTITUCIONAL ----------
w('## 11. Anclaje institucional disponible en el texto')
w()
txt = (df['titulo'].astype(str) + ' ' + df['contenido_completo'].astype(str)).str.lower()
pats = {
    'SEA / SEIA / evaluación ambiental': r'\bsea\b|servicio de evaluaci\w+ ambiental|\bseia\b|evaluaci\w+ de impacto ambiental',
    'RCA (mención)': r'\brca\b|resoluci\w+ de calificaci\w+ ambiental',
    'RCA con número': r'rca\s*n?[\W]{0,3}\s*\d{2,}',
    'EIA o DIA': r'estudio de impacto ambiental|declaraci\w+ de impacto ambiental',
    'SMA / Superintendencia': r'superintendencia del medio ambiente|\bsma\b',
    'Tribunal Ambiental': r'tribunal ambiental',
    'Comité de Ministros': r'comit\w{1,2} de ministros',
    'Corte Suprema': r'corte suprema',
    'Rol de causa': r'\brol\s+[a-z]?[-\s]?\d+[-\s]?\d{4}\b',
    'Consulta indígena / Convenio 169': r'consulta ind\w+gena|convenio 169',
    'Ley numerada (20.xxx / 21.xxx)': r'\bley\s+n?[\W]{0,3}\s*2[01][\.\s]\d{3}',
}
w('| Referente institucional | docs | % |')
w('|---|---:|---:|')
for k, v in pats.items():
    mm = txt.str.contains(v, regex=True, na=False)
    w(f'| {k} | {int(mm.sum())} | {100*mm.mean():.1f} |')
w()

sys.stdout.reconfigure(encoding='utf-8')
open(r'D:\Analisis conflictos\01_proyecto_universidad\09_metodologia\faro_model_research\tercera_generacion_2026_07_24\DESCRIPTIVOS_CORPUS_3742.md',
     'w', encoding='utf-8').write(out.getvalue())
print(out.getvalue())

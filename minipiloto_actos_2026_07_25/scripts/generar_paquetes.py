# -*- coding: utf-8 -*-
"""Genera los paquetes ciegos del mini-piloto de anotacion de actos.

DETERMINISTA. Reproduce exactamente los mismos 30 documentos y los mismos
identificadores opacos, dada la misma semilla y el mismo archivo de sal.

REGLA DE PUBLICACION: el texto de las noticias NO se versiona. Este script
escribe los paquetes completos en una carpeta local excluida de git, y en el
repositorio solo quedan las versiones sin texto (para auditar el diseno y
comprobar que no hay filtracion de respuestas).

REGLA DE CEGAMIENTO: la sal vive fuera del repositorio. Sin ella no puede
reconstruirse el mapa uid -> documento. Si el archivo de sal no existe, se
genera uno nuevo y aleatorio (nunca se reutiliza un mapeo anterior).

Uso:
    python generar_paquetes.py
"""
import pandas as pd, numpy as np, re, unicodedata, hashlib, json, os, secrets
from pathlib import Path

SEED = 20260725
CORPUS = Path(r'D:/Analisis conflictos/01_proyecto_universidad/01_bases_de_datos/'
              r'03_refiltro_api_qwen_y_base_actual/06_base_actual_fusionada_3742_incluidas.csv')
AQUI = Path(__file__).resolve().parent.parent
LOCAL = AQUI / '_local_no_versionar'          # fuera de git (.gitignore)
REPO = AQUI / 'paquetes'                       # versionado, SIN texto
SAL = LOCAL / 'sal_cegamiento.json'            # fuera de git

LOCAL.mkdir(exist_ok=True)
REPO.mkdir(exist_ok=True)

# ---------------------------------------------------------------- sal
if SAL.exists():
    sal = json.loads(SAL.read_text(encoding='utf-8'))
    print(f'Sal existente reutilizada: {SAL}')
else:
    sal = {'A': secrets.token_hex(16), 'B': secrets.token_hex(16),
           'creada': '2026-07-25', 'nota': 'No reutilizar en corridas posteriores.'}
    SAL.write_text(json.dumps(sal, indent=1), encoding='utf-8')
    print(f'Sal NUEVA generada en {SAL} — no versionar, no compartir con los anotadores.')

# ---------------------------------------------------------------- seleccion
df = pd.read_csv(CORPUS, low_memory=False)
df['anio'] = pd.to_numeric(df['fecha_iso'].astype(str).str.slice(0, 4), errors='coerce')


def deacc(x):
    return unicodedata.normalize('NFKD', str(x).lower()).encode('ascii', 'ignore').decode()


txt = df['contenido_completo'].astype(str)
blob = (df['titulo'].astype(str) + ' ' + txt).map(deacc)
acc = df['llm_contentious_action_type'].astype(str).map(deacc)
proj = df['llm_project_name'].astype(str).map(deacc)

m_boca = blob.str.contains(r'bocamina') | (blob.str.contains(r'coronel') & blob.str.contains(r'\benel\b|termoelectrica'))
m_quin = blob.str.contains(r'quintero|puchuncavi|concon|ventanas')
m_domi = blob.str.contains(r'dominga')
caso = pd.Series('', index=df.index)
caso[m_quin & ~m_boca & ~m_domi] = 'QUINTERO'
caso[m_boca & ~m_domi] = 'BOCAMINA'
caso[m_domi] = 'DOMINGA'
df['caso'] = caso

F = pd.DataFrame(index=df.index)
F['multi_accion'] = acc.str.contains(r',|;|/|\||\sy\s|\se\s', regex=True)
F['sin_proyecto'] = proj.str.strip().isin(['', 'nan', 'none'])
F['anuncio'] = blob.str.contains(
    r'anuncio que|anunciaron que|presentara|presentaran|advirtio que|advirtieron que|'
    r'solicitara|se prepara para|planea |proyecta |adelanto que|evalua presentar|amenazo con', regex=True)
F['retrospectivo'] = blob.str.contains(
    r'hace (?:dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|\d+) anos|anos despues|'
    r'aniversario|se remonta|desde (?:19|20)\d\d|en (?:19|20)[01]\d,|historic', regex=True)
F['decision_inst'] = blob.str.contains(
    r'aprobo|rechazo|fallo |sentencia|dictamin|resolucion de calificacion|sanciono|multa de|decreto|promulg', regex=True)
F['protesta_denuncia'] = acc.str.contains(r'protesta|denuncia|marcha|manifestacion|toma |corte de ruta|huelga')
F['fecha_explicita'] = blob.str.contains(
    r'\d{1,2} de (?:enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|setiembre|octubre|noviembre|diciembre)'
    r'|este (?:lunes|martes|miercoles|jueves|viernes|sabado|domingo)|ayer|anoche', regex=True)
F['sin_fecha_explicita'] = ~F['fecha_explicita']
F['texto_largo'] = txt.str.len() > 6000
F['texto_corto'] = txt.str.len() < 1500
EJES = ['multi_accion', 'sin_proyecto', 'anuncio', 'retrospectivo', 'decision_inst',
        'protesta_denuncia', 'fecha_explicita', 'sin_fecha_explicita', 'texto_corto', 'texto_largo']

tn = df['titulo'].astype(str).str.lower().str.replace(r'[^a-z0-9 ]', ' ', regex=True).str.replace(r'\s+', ' ', regex=True).str.strip()
elegible = (txt.str.len() >= 600) & df['fecha_iso'].notna() & (df['caso'] != '') & ~tn.duplicated(keep='first')

rng = np.random.default_rng(SEED)
seleccion = []
for c in ['DOMINGA', 'BOCAMINA', 'QUINTERO']:
    pool = df.index[(df['caso'] == c) & elegible].to_numpy()
    rng.shuffle(pool)
    elegidos, cubiertos = [], set()
    while len(elegidos) < 10:
        faltan = [e for e in EJES if e not in cubiertos]
        mejor, mejor_g = None, -1
        for i in pool:
            if i in elegidos:
                continue
            g = sum(1 for e in faltan if F.at[i, e])
            if g > mejor_g:
                mejor, mejor_g = i, g
        if mejor is None:
            break
        elegidos.append(mejor)
        for e in EJES:
            if F.at[mejor, e]:
                cubiertos.add(e)
        if mejor_g == 0 and not faltan:
            restantes = [i for i in pool if i not in elegidos]
            ya = sorted(df.loc[elegidos, 'anio'].dropna().tolist())
            restantes.sort(key=lambda i: -min([abs(df.at[i, 'anio'] - a) for a in ya] or [0]))
            elegidos.extend(restantes[:10 - len(elegidos)])
            break
    seleccion.extend(elegidos[:10])

sel = df.loc[seleccion].copy()
for e in EJES:
    sel[e] = F.loc[seleccion, e]


def opaco(pref, doc_id, s):
    return f'{pref}-' + hashlib.sha256(f'{s}|{doc_id}'.encode()).hexdigest()[:8].upper()


sel['uid_A'] = [opaco('MPA', i, sal['A']) for i in sel['id']]
sel['uid_B'] = [opaco('MPB', i, sal['B']) for i in sel['id']]
assert sel['uid_A'].nunique() == 30 and sel['uid_B'].nunique() == 30, 'colision de uid'

# ------------------------------------------------- registro de muestra (repo, SIN texto)
# NO se versionan `id`, `fecha_iso` exacta ni `dominio_fuente`: cruzados con una busqueda
# publica permiten reidentificar los documentos del paquete. Solo ano, ano-mes y ejes.
muestra = sel[['caso', 'anio'] + EJES].copy()
muestra.insert(0, 'n', range(1, 31))
muestra.insert(3, 'periodo', sel['fecha_iso'].astype(str).str.slice(0, 7).values)
muestra.insert(4, 'n_chars_texto', txt.loc[seleccion].str.len().values)
muestra.to_csv(AQUI / 'MUESTRA_MINIPILOTO.csv', index=False, encoding='utf-8')

# ------------------------------------------------- mapa privado (LOCAL, nunca al repo)
mapa = sel[['id', 'uid_A', 'uid_B', 'caso', 'titulo']].copy()
mapa.to_csv(LOCAL / 'MAPA_CEGAMIENTO_PRIVADO.csv', index=False, encoding='utf-8')

# ------------------------------------------------- paquetes
COLS_RESP = ['uid_documento', 'mencion_id', 'span_inicio', 'span_fin', 'span_textual',
             'estatus_realizativo', 'clase_de_acto',
             'acto_compuesto', 'modalidades', 'actor_ejecutor', 'actor_destinatario',
             'objeto_institucional', 'objeto_territorial', 'fecha_acto', 'precision_temporal',
             'estado_ejecucion', 'vinculo_ejecucion', 'evidencia_textual', 'confianza',
             'correferencia_con', 'nota']
COLS_TIEMPO = ['uid_documento', 'bloque', 'minutos', 'observacion']

for quien, ucol, ssal in [('A', 'uid_A', sal['A']), ('B', 'uid_B', sal['B'])]:
    # orden distinto por anotador: evita comparacion posicional entre paquetes
    orden = np.random.default_rng(int(hashlib.sha256(ssal.encode()).hexdigest()[:8], 16)).permutation(len(sel))
    p = sel.iloc[orden]
    doc_full = pd.DataFrame({
        'uid_documento': p[ucol].values,
        'orden': range(1, len(p) + 1),
        'titulo': p['titulo'].values,
        'fecha_publicacion': p['fecha_iso'].astype(str).str.slice(0, 10).values,
        'medio': p['dominio_fuente'].fillna('(no registrado)').values,
        'texto_completo': p['contenido_completo'].astype(str).values,
    })
    doc_full.to_csv(LOCAL / f'PAQUETE_ANOTADOR_{quien}.csv', index=False, encoding='utf-8')
    # version versionable: identica pero sin texto ni titulo
    doc_full.drop(columns=['texto_completo', 'titulo']).assign(
        texto_completo='(no versionado: generar con scripts/generar_paquetes.py)',
        titulo='(no versionado)').to_csv(
        REPO / f'PAQUETE_ANOTADOR_{quien}_SIN_TEXTO.csv', index=False, encoding='utf-8')
    # hoja de respuestas en blanco, una fila por mencion (el anotador agrega filas)
    pd.DataFrame(columns=COLS_RESP).to_csv(
        LOCAL / f'RESPUESTAS_ANOTADOR_{quien}.csv', index=False, encoding='utf-8')
    pd.DataFrame(columns=COLS_RESP).to_csv(
        REPO / f'RESPUESTAS_ANOTADOR_{quien}_PLANTILLA.csv', index=False, encoding='utf-8')
    # registro de tiempos: una fila por documento, para detectar fatiga y casos costosos
    pd.DataFrame({'uid_documento': doc_full['uid_documento'], 'bloque': '', 'minutos': '',
                  'observacion': ''}).to_csv(
        LOCAL / f'REGISTRO_TIEMPOS_{quien}.csv', index=False, encoding='utf-8')
    pd.DataFrame(columns=COLS_TIEMPO).to_csv(
        REPO / f'REGISTRO_TIEMPOS_{quien}_PLANTILLA.csv', index=False, encoding='utf-8')

# ------------------------------------------------- ENTRENAMIENTO (fuera de la muestra)
# 5 documentos que NO estan entre los 30 evaluados. Mismos documentos para ambos
# anotadores y mismo identificador: en el entrenamiento se discute en conjunto.
ent_sel = []
rng_e = np.random.default_rng(SEED + 1)
for c, k in [('DOMINGA', 2), ('BOCAMINA', 2), ('QUINTERO', 1)]:
    pool = [i for i in df.index[(df['caso'] == c) & elegible] if i not in seleccion]
    rng_e.shuffle(pool)
    # preferir documentos de dificultad media: ni el mas corto ni el mas largo
    pool.sort(key=lambda i: abs(txt.loc[i].__len__() - 4000))
    ent_sel.extend(pool[:k])
assert not (set(ent_sel) & set(seleccion)), 'un documento de entrenamiento esta en la muestra evaluada'
ent = df.loc[ent_sel]
ent_pkg = pd.DataFrame({
    'uid_documento': [f'ENT-{n:02d}' for n in range(1, len(ent) + 1)],
    'orden': range(1, len(ent) + 1),
    'titulo': ent['titulo'].values,
    'fecha_publicacion': ent['fecha_iso'].astype(str).str.slice(0, 10).values,
    'medio': ent['dominio_fuente'].fillna('(no registrado)').values,
    'texto_completo': ent['contenido_completo'].astype(str).values,
})
ent_pkg.to_csv(LOCAL / 'PAQUETE_ENTRENAMIENTO.csv', index=False, encoding='utf-8')
ent_pkg.drop(columns=['texto_completo', 'titulo']).assign(
    texto_completo='(no versionado)', titulo='(no versionado)').to_csv(
    REPO / 'PAQUETE_ENTRENAMIENTO_SIN_TEXTO.csv', index=False, encoding='utf-8')
for quien in ['A', 'B']:
    pd.DataFrame(columns=COLS_RESP).to_csv(
        LOCAL / f'RESPUESTAS_ENTRENAMIENTO_{quien}.csv', index=False, encoding='utf-8')
pd.DataFrame(columns=COLS_RESP).to_csv(
    REPO / 'RESPUESTAS_ENTRENAMIENTO_PLANTILLA.csv', index=False, encoding='utf-8')
# registro de la muestra de entrenamiento, sin identificadores
pd.DataFrame({'uid_documento': ent_pkg['uid_documento'],
              'caso': ent['caso'].values,
              'anio': ent['anio'].values,
              'n_chars_texto': ent['contenido_completo'].astype(str).str.len().values}).to_csv(
    AQUI / 'MUESTRA_ENTRENAMIENTO.csv', index=False, encoding='utf-8')

# ------------------------------------------------- verificacion antifiltracion
PROHIBIDAS = [c for c in df.columns if c.startswith('llm_') or c.startswith('geo_')] + \
             ['id', 'url', 'URL_Directa', 'content_hash']
for quien in ['A', 'B']:
    for ruta in [LOCAL / f'PAQUETE_ANOTADOR_{quien}.csv', REPO / f'PAQUETE_ANOTADOR_{quien}_SIN_TEXTO.csv']:
        cols = pd.read_csv(ruta, nrows=0).columns.tolist()
        fugas = [c for c in cols if c in PROHIBIDAS]
        assert not fugas, f'FUGA en {ruta.name}: {fugas}'
# los dos paquetes no comparten ningun identificador
a = set(pd.read_csv(LOCAL / 'PAQUETE_ANOTADOR_A.csv')['uid_documento'])
b = set(pd.read_csv(LOCAL / 'PAQUETE_ANOTADOR_B.csv')['uid_documento'])
assert not (a & b), 'los uid de A y B se solapan'
# los documentos de entrenamiento no estan en ninguno de los dos paquetes evaluados
tent = set(pd.read_csv(LOCAL / 'PAQUETE_ENTRENAMIENTO.csv')['texto_completo'].astype(str))
teval = set(pd.read_csv(LOCAL / 'PAQUETE_ANOTADOR_A.csv')['texto_completo'].astype(str))
assert not (tent & teval), 'un documento de entrenamiento aparece en la muestra evaluada'

print(f'\nOK. Paquetes completos en: {LOCAL}')
print(f'    Versiones sin texto en: {REPO}')
print(f'    Verificado: sin columnas llm_*/geo_*/url/id; uid de A y B disjuntos.')
print(f'\nComposicion:')
print(sel['caso'].value_counts().to_string())
print(f'\nEjes de dificultad cubiertos: {sel[EJES].sum().to_dict()}')

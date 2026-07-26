# -*- coding: utf-8 -*-
"""Componentes de analisis del mini-piloto de actos.

Implementa exactamente lo preinscrito en PLAN_ANALISIS_FIABILIDAD.md y las
validaciones de ESQUEMA_RESULTADOS.md. NO contiene datos ni respuestas: solo
funciones puras, para que puedan probarse de extremo a extremo antes de que
exista una sola anotacion humana.

Componentes:
  1. validar_respuestas      — las diez validaciones del esquema
  2. emparejar_por_offsets   — solapamiento >=1 caracter + asignacion hungara
  3. f1_deteccion            — precision, recall, F1 de deteccion de menciones
  4. alfa_krippendorff_nominal — metrica nominal de atributos
  5. cerrar_cadenas          — cierre transitivo de correferencia
  6. metricas_correferencia  — MUC, B3, CEAF-phi4, CoNLL F1, LEA
"""
from __future__ import annotations
import re
import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment

ESTATUS = ['realizado', 'anunciado', 'retrospectivo', 'proyectado_por_tercero',
           'estado_o_consecuencia', 'discurso_sin_acto']
CLASES = ['decision_institucional', 'procedimiento_administrativo', 'accion_judicial',
          'accion_colectiva', 'accion_discursiva_formal', 'acto_de_mercado_o_corporativo',
          'instancia_participativa', 'INDECIDIBLE', 'SIN_ACTO']
PRECISIONES = ['dia', 'mes', 'anio', 'desconocida']
EJECUCION = ['ejecutado', 'abandonado', 'desconocido']
COLS_RESP = ['uid_documento', 'mencion_id', 'span_inicio', 'span_fin', 'span_textual',
             'estatus_realizativo', 'clase_de_acto', 'acto_compuesto', 'modalidades',
             'actor_ejecutor', 'actor_destinatario', 'objeto_institucional',
             'objeto_territorial', 'fecha_acto', 'precision_temporal', 'estado_ejecucion',
             'vinculo_ejecucion', 'evidencia_textual', 'confianza', 'correferencia_con', 'nota']


def _vacio(x) -> bool:
    return x is None or (isinstance(x, float) and np.isnan(x)) or str(x).strip() == '' or str(x) == 'nan'


def _lista(x):
    if _vacio(x):
        return []
    return [p.strip() for p in str(x).split(';') if p.strip()]


# ---------------------------------------------------------------- 1. validacion
def validar_respuestas(resp: pd.DataFrame, paquete: pd.DataFrame, prefijo_uid: str) -> list[dict]:
    """Devuelve una lista de incidencias. Lista vacia = todo valido.

    Cada incidencia: {'regla': int, 'fila': idx|None, 'mencion_id': str|None, 'detalle': str}
    """
    inc = []

    def add(regla, detalle, fila=None, mid=None):
        inc.append({'regla': regla, 'fila': fila, 'mencion_id': mid, 'detalle': detalle})

    faltan = [c for c in COLS_RESP if c not in resp.columns]
    if faltan:
        add(0, f'faltan columnas: {faltan}')
        return inc

    textos = dict(zip(paquete['uid_documento'], paquete['texto_completo'].astype(str)))
    uids_paq = set(textos)

    # R1 uid pertenece al paquete
    for i, r in resp.iterrows():
        if r['uid_documento'] not in uids_paq:
            add(1, f"uid ajeno al paquete: {r['uid_documento']}", i, r['mencion_id'])

    # R2 todos los documentos aparecen
    for u in sorted(uids_paq - set(resp['uid_documento'])):
        add(2, f'documento sin ninguna fila: {u}')

    # R3 mencion_id unico y con prefijo correcto
    dup = resp['mencion_id'][resp['mencion_id'].duplicated()].tolist()
    for d in dup:
        add(3, f'mencion_id duplicado: {d}')
    for i, r in resp.iterrows():
        if not str(r['mencion_id']).startswith(str(r['uid_documento']) + '-M'):
            add(3, f"mencion_id no deriva de su uid: {r['mencion_id']}", i, r['mencion_id'])
        if not str(r['mencion_id']).startswith(prefijo_uid):
            add(3, f"prefijo de anotador incorrecto: {r['mencion_id']}", i, r['mencion_id'])

    # R4 enums
    for i, r in resp.iterrows():
        m00 = str(r['mencion_id']).endswith('-M00')
        if not m00 and str(r['estatus_realizativo']) not in ESTATUS:
            add(4, f"estatus invalido: {r['estatus_realizativo']}", i, r['mencion_id'])
        if str(r['clase_de_acto']) not in CLASES:
            add(4, f"clase invalida: {r['clase_de_acto']}", i, r['mencion_id'])
        if not m00 and str(r['precision_temporal']) not in PRECISIONES:
            add(4, f"precision invalida: {r['precision_temporal']}", i, r['mencion_id'])
        if not m00 and str(r['acto_compuesto']) not in ('si', 'no'):
            add(4, f"acto_compuesto invalido: {r['acto_compuesto']}", i, r['mencion_id'])
        if str(r['confianza']) not in ('alta', 'media', 'baja'):
            add(4, f"confianza invalida: {r['confianza']}", i, r['mencion_id'])

    ids = set(resp['mencion_id'])
    corref = {r['mencion_id']: set(_lista(r['correferencia_con'])) for _, r in resp.iterrows()}

    # R5 correferencia: existente y simetrica
    for mid, otros in corref.items():
        for o in otros:
            if o not in ids:
                add(5, f'correferencia a mencion inexistente: {mid} -> {o}', None, mid)
            elif mid not in corref.get(o, set()):
                add(5, f'correferencia ASIMETRICA: {mid} -> {o} pero no al reves', None, mid)
            if o == mid:
                add(5, f'correferencia consigo misma: {mid}', None, mid)

    # R6 offsets
    for i, r in resp.iterrows():
        if str(r['mencion_id']).endswith('-M00'):
            continue
        t = textos.get(r['uid_documento'])
        if t is None:
            continue
        try:
            ini, fin = int(r['span_inicio']), int(r['span_fin'])
        except (TypeError, ValueError):
            add(6, f'offsets no enteros: {r["span_inicio"]!r},{r["span_fin"]!r}', i, r['mencion_id'])
            continue
        span = str(r['span_textual'])
        if not (0 <= ini < fin <= len(t)):
            add(6, f'offsets fuera de rango: [{ini},{fin}) sobre texto de {len(t)}', i, r['mencion_id'])
            continue
        if fin - ini != len(span):
            add(6, f'longitud no coincide: fin-ini={fin - ini} vs len(span)={len(span)}', i, r['mencion_id'])
        if t[ini:fin] != span:
            add(6, f'texto[{ini}:{fin}] != span_textual', i, r['mencion_id'])

    # R7 coherencia fecha / precision
    for i, r in resp.iterrows():
        if str(r['mencion_id']).endswith('-M00'):
            continue
        p, f = str(r['precision_temporal']), str(r['fecha_acto'])
        if p == 'desconocida' and not _vacio(r['fecha_acto']):
            add(7, 'precision desconocida pero fecha no vacia', i, r['mencion_id'])
        if p == 'dia' and not re.fullmatch(r'\d{4}-\d{2}-\d{2}', f):
            add(7, f'precision dia con fecha {f!r}', i, r['mencion_id'])
        if p == 'mes' and not re.fullmatch(r'\d{4}-\d{2}', f):
            add(7, f'precision mes con fecha {f!r}', i, r['mencion_id'])
        if p == 'anio' and not re.fullmatch(r'\d{4}', f):
            add(7, f'precision anio con fecha {f!r}', i, r['mencion_id'])

    # R8 modalidades <-> acto_compuesto
    for i, r in resp.iterrows():
        comp = str(r['acto_compuesto']) == 'si'
        mods = not _vacio(r['modalidades'])
        if comp != mods:
            add(8, f'acto_compuesto={r["acto_compuesto"]} y modalidades={"no vacio" if mods else "vacio"}',
                i, r['mencion_id'])

    # R9 estado_ejecucion solo si anunciado
    for i, r in resp.iterrows():
        anun = str(r['estatus_realizativo']) == 'anunciado'
        ee = not _vacio(r['estado_ejecucion'])
        if anun and not ee:
            add(9, 'estatus anunciado sin estado_ejecucion', i, r['mencion_id'])
        if not anun and ee:
            add(9, f'estado_ejecucion en estatus {r["estatus_realizativo"]}', i, r['mencion_id'])
        if ee and str(r['estado_ejecucion']) not in EJECUCION:
            add(9, f'estado_ejecucion invalido: {r["estado_ejecucion"]}', i, r['mencion_id'])

    # R10 vinculo_ejecucion existente y distinto de correferencia
    for i, r in resp.iterrows():
        v = r['vinculo_ejecucion']
        if _vacio(v):
            continue
        if str(v) not in ids:
            add(10, f'vinculo_ejecucion a mencion inexistente: {v}', i, r['mencion_id'])
        if str(v) in corref.get(r['mencion_id'], set()):
            add(10, f'{v} esta a la vez en vinculo_ejecucion y correferencia_con', i, r['mencion_id'])
    return inc


def ocurrencias_del_span(resp: pd.DataFrame, paquete: pd.DataFrame) -> pd.Series:
    """Cuantas veces aparece span_textual en su documento. >1 => la desambiguacion
    por offsets fue necesaria."""
    textos = dict(zip(paquete['uid_documento'], paquete['texto_completo'].astype(str)))
    out = []
    for _, r in resp.iterrows():
        if str(r['mencion_id']).endswith('-M00'):
            out.append(0)
            continue
        t = textos.get(r['uid_documento'], '')
        s = str(r['span_textual'])
        out.append(t.count(s) if s else 0)
    return pd.Series(out, index=resp.index, name='ocurrencias_del_span')


# ---------------------------------------------------------------- 2. emparejamiento
def _solape(a, b) -> int:
    return max(0, min(a[1], b[1]) - max(a[0], b[0]))


def emparejar_por_offsets(respA: pd.DataFrame, respB: pd.DataFrame, criterio='min1'):
    """Empareja menciones por solapamiento de offsets, documento a documento,
    con asignacion hungara maximizando caracteres solapados.

    criterio: 'min1' (>=1 caracter) o 'p50' (>=50% del span mas corto).
    Devuelve (pares, sinA, sinB): pares = [(mid_A, mid_B, solape_chars)].
    """
    def spans(df):
        d = {}
        for _, r in df.iterrows():
            if str(r['mencion_id']).endswith('-M00'):
                continue
            d.setdefault(r['uid_documento'], []).append(
                (str(r['mencion_id']), int(r['span_inicio']), int(r['span_fin'])))
        return d

    SA, SB = spans(respA), spans(respB)
    # el emparejamiento es por documento; A y B usan uid distintos, asi que se
    # alinean por posicion en el orden canonico del mapa (lo hace el llamador
    # pasando respB ya traducida al uid de A).
    pares, usadosA, usadosB = [], set(), set()
    for doc in set(SA) | set(SB):
        la, lb = SA.get(doc, []), SB.get(doc, [])
        if not la or not lb:
            continue
        M = np.zeros((len(la), len(lb)), dtype=float)
        for i, (_, ai, af) in enumerate(la):
            for j, (_, bi, bf) in enumerate(lb):
                s = _solape((ai, af), (bi, bf))
                if criterio == 'p50':
                    corto = min(af - ai, bf - bi)
                    if corto == 0 or s / corto < 0.5:
                        s = 0
                M[i, j] = s
        fi, cj = linear_sum_assignment(-M)
        for i, j in zip(fi, cj):
            if M[i, j] > 0:
                pares.append((la[i][0], lb[j][0], int(M[i, j])))
                usadosA.add(la[i][0])
                usadosB.add(lb[j][0])
    todosA = {m for l in SA.values() for m, _, _ in l}
    todosB = {m for l in SB.values() for m, _, _ in l}
    return pares, sorted(todosA - usadosA), sorted(todosB - usadosB)


# ---------------------------------------------------------------- 3. F1 deteccion
def f1_deteccion(pares, sinA, sinB) -> dict:
    n = len(pares)
    totA, totB = n + len(sinA), n + len(sinB)
    prec = n / totB if totB else 0.0
    rec = n / totA if totA else 0.0
    f1 = 2 * prec * rec / (prec + rec) if (prec + rec) else 0.0
    return {'emparejadas': n, 'total_A': totA, 'total_B': totB,
            'precision': round(prec, 4), 'recall': round(rec, 4), 'f1': round(f1, 4)}


# ---------------------------------------------------------------- 4. alfa nominal
def alfa_krippendorff_nominal(a: list, b: list) -> float:
    """Alfa de Krippendorff para dos codificadores, metrica nominal, sin datos
    faltantes. Implementacion directa de la definicion (Do/De)."""
    assert len(a) == len(b)
    n_u = len(a)
    if n_u == 0:
        return float('nan')
    # desacuerdo observado
    Do = sum(1 for x, y in zip(a, b) if x != y) / n_u
    # desacuerdo esperado sobre el conjunto de todos los valores emitidos
    vals = list(a) + list(b)
    N = len(vals)
    if N <= 1:
        return float('nan')
    from collections import Counter
    c = Counter(vals)
    # De = 1 - sum n_c(n_c-1) / (N(N-1))   (probabilidad de coincidencia por azar)
    coincidencia = sum(v * (v - 1) for v in c.values()) / (N * (N - 1))
    De = 1 - coincidencia
    if De == 0:
        return float('nan')
    return 1 - Do / De


# ---------------------------------------------------------------- 5. cierre de cadenas
def cerrar_cadenas(resp: pd.DataFrame) -> tuple[dict, dict]:
    """Cierre transitivo de correferencia_con. Devuelve (cadenas, meta) donde
    cadenas = {acto_id: set(mencion_id)} y meta informa cuantos actos se formaron
    por transitividad y no por declaracion directa."""
    padre = {m: m for m in resp['mencion_id']}

    def find(x):
        while padre[x] != x:
            padre[x] = padre[padre[x]]
            x = padre[x]
        return x

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry:
            padre[ry] = rx

    directos = set()
    for _, r in resp.iterrows():
        for o in _lista(r['correferencia_con']):
            if o in padre:
                union(r['mencion_id'], o)
                directos.add(frozenset((r['mencion_id'], o)))
    grupos = {}
    for m in resp['mencion_id']:
        grupos.setdefault(find(m), set()).add(m)
    cadenas = {f'A{idx:03d}': v for idx, (_, v) in enumerate(sorted(grupos.items()), 1)}
    # pares implicados por el cierre que nadie declaro
    implicados = set()
    for v in cadenas.values():
        vs = sorted(v)
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                implicados.add(frozenset((vs[i], vs[j])))
    meta = {'cadenas': len(cadenas),
            'singletons': sum(1 for v in cadenas.values() if len(v) == 1),
            'pares_declarados': len(directos),
            'pares_por_transitividad': len(implicados - directos)}
    return cadenas, meta


# ---------------------------------------------------------------- 6. correferencia
def _to_sets(cadenas: dict, restringir: set | None = None) -> list[set]:
    out = []
    for v in cadenas.values():
        s = set(v) if restringir is None else (set(v) & restringir)
        if s:
            out.append(s)
    return out


def muc(key: list[set], resp: list[set]) -> tuple[float, float, float]:
    def _f(a, b):
        num = den = 0
        for s in a:
            den += len(s) - 1
            part = sum(1 for t in b if s & t)
            num += len(s) - part
        return num / den if den else 0.0
    r = _f(key, resp)
    p = _f(resp, key)
    f = 2 * p * r / (p + r) if (p + r) else 0.0
    return p, r, f


def b_cubed(key: list[set], resp: list[set]) -> tuple[float, float, float]:
    k = {m: s for s in key for m in s}
    q = {m: s for s in resp for m in s}
    ments = set(k) & set(q)
    if not ments:
        return 0.0, 0.0, 0.0
    p = sum(len(k[m] & q[m]) / len(q[m]) for m in ments) / len(ments)
    r = sum(len(k[m] & q[m]) / len(k[m]) for m in ments) / len(ments)
    f = 2 * p * r / (p + r) if (p + r) else 0.0
    return p, r, f


def ceaf_phi4(key: list[set], resp: list[set]) -> tuple[float, float, float]:
    if not key or not resp:
        return 0.0, 0.0, 0.0
    M = np.zeros((len(key), len(resp)))
    for i, s in enumerate(key):
        for j, t in enumerate(resp):
            M[i, j] = 2 * len(s & t) / (len(s) + len(t)) if (len(s) + len(t)) else 0.0
    fi, cj = linear_sum_assignment(-M)
    total = M[fi, cj].sum()
    p = total / len(resp)
    r = total / len(key)
    f = 2 * p * r / (p + r) if (p + r) else 0.0
    return p, r, f


def lea(key: list[set], resp: list[set]) -> tuple[float, float, float]:
    def _link(s):
        n = len(s)
        return n * (n - 1) / 2 if n > 1 else 0.0

    def _f(a, b):
        num = den = 0.0
        for s in a:
            den += len(s)
            if len(s) == 1:
                num += len(s) * (1.0 if any(s == t for t in b) else 0.0)
                continue
            enlaces = _link(s)
            compartidos = sum(_link(s & t) for t in b)
            num += len(s) * (compartidos / enlaces if enlaces else 0.0)
        return num / den if den else 0.0
    r = _f(key, resp)
    p = _f(resp, key)
    f = 2 * p * r / (p + r) if (p + r) else 0.0
    return p, r, f


def metricas_correferencia(cadA: dict, cadB: dict, restringir: set | None = None) -> dict:
    K, R = _to_sets(cadA, restringir), _to_sets(cadB, restringir)
    pm, rm, fm = muc(K, R)
    pb, rb, fb = b_cubed(K, R)
    pc, rc, fc = ceaf_phi4(K, R)
    pl, rl, fl = lea(K, R)
    return {'MUC': (round(pm, 4), round(rm, 4), round(fm, 4)),
            'B3': (round(pb, 4), round(rb, 4), round(fb, 4)),
            'CEAF_phi4': (round(pc, 4), round(rc, 4), round(fc, 4)),
            'LEA': (round(pl, 4), round(rl, 4), round(fl, 4)),
            'CoNLL_F1': round((fm + fb + fc) / 3, 4)}

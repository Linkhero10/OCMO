# -*- coding: utf-8 -*-
"""Prueba de integracion de extremo a extremo del mini-piloto de actos.

QUE ES: una prueba TECNICA del instrumento. Ejecuta de verdad el validador, el
emparejamiento por offsets, la asignacion hungara, el F1 de deteccion, una
metrica nominal de atributos, el cierre de cadenas de correferencia y las
metricas de correferencia.

QUE NO ES: no contiene respuestas humanas, no simula un gold, no produce datos
del experimento. Todas sus filas son FIXTURES SINTETICOS, marcados con el
prefijo `FIX-` y con la palabra FIXTURE en su columna `nota`. Se construyen
sobre dos documentos de entrenamiento (ENT-01, ENT-02) que ya estan excluidos de
la muestra evaluada; los fixtures estan ademas excluidos del experimento y no se
incorporan al manifiesto como respuestas.

Uso:
    python tests/test_integracion_minipiloto.py
Codigo de salida 0 si todas las condiciones pasan.
"""
from __future__ import annotations
import sys, io, os, csv
from pathlib import Path

AQUI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(AQUI / 'scripts'))

import pandas as pd  # noqa: E402
import analisis_minipiloto as an  # noqa: E402

LOCAL = AQUI / '_local_no_versionar'
TMP = LOCAL / '_fixtures_tecnicos'
RESULT = []
FALLOS = 0


def check(cond, etiqueta, detalle=''):
    global FALLOS
    if not cond:
        FALLOS += 1
    RESULT.append(f'[{"OK  " if cond else "FALLA"}] {etiqueta}' + (f' -> {detalle}' if detalle else ''))
    return cond


def seccion(t):
    RESULT.append('')
    RESULT.append(f'=== {t} ===')


FILA_BASE = {c: '' for c in an.COLS_RESP}


def fila(**kw):
    f = dict(FILA_BASE)
    f['acto_compuesto'] = 'no'
    f['confianza'] = 'alta'
    f['precision_temporal'] = 'desconocida'
    f['nota'] = 'FIXTURE TECNICO - excluido del experimento'
    f.update(kw)
    return f


# ---------------------------------------------------------------------------
def main():
    seccion('0. INSUMOS')
    pk = LOCAL / 'PAQUETE_ENTRENAMIENTO.csv'
    if not check(pk.exists(), 'Existe el paquete de entrenamiento', str(pk)):
        return 1
    paq = pd.read_csv(pk)
    paq = paq[paq['uid_documento'].isin(['ENT-01', 'ENT-02'])].reset_index(drop=True)
    check(len(paq) == 2, 'Se usan 2 documentos de entrenamiento como base tecnica', f'{len(paq)}')
    T1 = str(paq.loc[paq.uid_documento == 'ENT-01', 'texto_completo'].iloc[0])
    T2 = str(paq.loc[paq.uid_documento == 'ENT-02', 'texto_completo'].iloc[0])

    # --- localizar material para los fixtures -------------------------------
    import re, collections
    # span con acentos y, si existe, comillas y salto de linea
    m = re.search(r'[^\n]{40,80}[áéíóúñ][^\n]{10,60}', T1)
    check(m is not None, 'Se localiza un span con acentos en ENT-01')
    SPAN_OK, INI_OK = m.group(0), m.start()
    FIN_OK = INI_OK + len(SPAN_OK)
    # palabra repetida (aparece >=2 veces): sirve para la desambiguacion
    pals = re.findall(r'[A-Za-zÁÉÍÓÚáéíóúñÑ]{7,}', T1)
    rep = [w for w, c in collections.Counter(pals).items() if c >= 2]
    check(bool(rep), 'Se localiza una cadena repetida en ENT-01', str(rep[:3]))
    REPE = rep[0]
    pos = [mm.start() for mm in re.finditer(re.escape(REPE), T1)]
    check(len(pos) >= 2, f'La cadena {REPE!r} aparece >=2 veces', f'{len(pos)} ocurrencias')
    P1, P2 = pos[0], pos[1]

    seccion('1. CONSTRUCCION DE FIXTURES SINTETICOS')
    # ---- A: offsets correctos, repetida en 2a posicion, -M00, anuncio+ejecucion
    A = pd.DataFrame([
        # (i) span correcto
        fila(uid_documento='ENT-01', mencion_id='ENT-01-M01', span_inicio=INI_OK, span_fin=FIN_OK,
             span_textual=SPAN_OK, estatus_realizativo='realizado',
             clase_de_acto='decision_institucional', actor_ejecutor='Comite de Ministros'),
        # (iv) cadena repetida: A marca la SEGUNDA ocurrencia
        fila(uid_documento='ENT-01', mencion_id='ENT-01-M02', span_inicio=P2, span_fin=P2 + len(REPE),
             span_textual=REPE, estatus_realizativo='retrospectivo',
             clase_de_acto='accion_colectiva', actor_ejecutor='organizaciones'),
        # (viii) correferencia simetrica valida (con M04)
        fila(uid_documento='ENT-01', mencion_id='ENT-01-M03', span_inicio=INI_OK + 200,
             span_fin=INI_OK + 240, span_textual=T1[INI_OK + 200:INI_OK + 240],
             estatus_realizativo='realizado', clase_de_acto='accion_discursiva_formal',
             actor_ejecutor='gremios', correferencia_con='ENT-01-M04'),
        fila(uid_documento='ENT-01', mencion_id='ENT-01-M04', span_inicio=INI_OK + 300,
             span_fin=INI_OK + 335, span_textual=T1[INI_OK + 300:INI_OK + 335],
             estatus_realizativo='realizado', clase_de_acto='accion_discursiva_formal',
             actor_ejecutor='gremios', correferencia_con='ENT-01-M03'),
        # (xi) anuncio y ejecucion como actos DISTINTOS, unidos por vinculo_ejecucion
        fila(uid_documento='ENT-02', mencion_id='ENT-02-M01', span_inicio=10, span_fin=60,
             span_textual=T2[10:60], estatus_realizativo='anunciado',
             clase_de_acto='accion_judicial', actor_ejecutor='diputados',
             estado_ejecucion='ejecutado', vinculo_ejecucion='ENT-02-M02'),
        fila(uid_documento='ENT-02', mencion_id='ENT-02-M02', span_inicio=200, span_fin=250,
             span_textual=T2[200:250], estatus_realizativo='realizado',
             clase_de_acto='accion_judicial', actor_ejecutor='diputados'),
    ])
    # ---- B: mismos documentos; solapes parciales, 1-vs-2, y un -M00
    B = pd.DataFrame([
        # (v) solape PARCIAL con A-M01
        fila(uid_documento='ENT-01', mencion_id='ENT-01-M01', span_inicio=INI_OK + 20,
             span_fin=FIN_OK + 30, span_textual=T1[INI_OK + 20:FIN_OK + 30],
             estatus_realizativo='realizado', clase_de_acto='decision_institucional',
             actor_ejecutor='Comite de Ministros'),
        # (vi) segunda candidata para la MISMA mencion de A: solapa menos
        fila(uid_documento='ENT-01', mencion_id='ENT-01-M02', span_inicio=FIN_OK - 5,
             span_fin=FIN_OK + 60, span_textual=T1[FIN_OK - 5:FIN_OK + 60],
             estatus_realizativo='realizado', clase_de_acto='accion_colectiva',
             actor_ejecutor='organizaciones'),
        # correferencia simetrica, para comparar cadenas
        fila(uid_documento='ENT-01', mencion_id='ENT-01-M03', span_inicio=INI_OK + 205,
             span_fin=INI_OK + 245, span_textual=T1[INI_OK + 205:INI_OK + 245],
             estatus_realizativo='realizado', clase_de_acto='accion_discursiva_formal',
             actor_ejecutor='gremios', correferencia_con='ENT-01-M04'),
        fila(uid_documento='ENT-01', mencion_id='ENT-01-M04', span_inicio=INI_OK + 305,
             span_fin=INI_OK + 340, span_textual=T1[INI_OK + 305:INI_OK + 340],
             estatus_realizativo='anunciado', clase_de_acto='accion_discursiva_formal',
             actor_ejecutor='gremios', correferencia_con='ENT-01-M03',
             estado_ejecucion='desconocido'),
        # (vii) documento sin menciones
        fila(uid_documento='ENT-02', mencion_id='ENT-02-M00', clase_de_acto='SIN_ACTO',
             acto_compuesto='', precision_temporal='', confianza='alta'),
    ])
    check(len(A) == 6 and len(B) == 5, 'Fixtures A y B construidos', f'A={len(A)}, B={len(B)}')
    check(all('FIXTURE' in str(x) for x in A['nota']) and all('FIXTURE' in str(x) for x in B['nota']),
          'Todas las filas estan marcadas como FIXTURE TECNICO')

    seccion('2. VALIDADOR — CASOS QUE DEBEN PASAR')
    incA = an.validar_respuestas(A, paq, 'ENT-')
    # A no cubre ENT-02 con -M00 ni ENT-01 completo: la regla 2 exige todos los docs
    r2 = [i for i in incA if i['regla'] == 2]
    otros = [i for i in incA if i['regla'] != 2]
    check(not otros, '(i) span con offsets correctos: sin incidencias de offsets ni enums',
          str(otros[:2]))
    check(not r2, 'Ambos documentos aparecen en A', str(r2))
    incB = an.validar_respuestas(B, paq, 'ENT-')
    check(not incB, '(vii) documento -M00 valido y sin incidencias', str(incB[:2]))

    seccion('3. VALIDADOR — CASOS QUE DEBEN FALLAR')
    # (ii) span_inicio desplazado — variante A: cambia la longitud
    A2 = A.copy()
    A2.loc[0, 'span_inicio'] = int(A2.loc[0, 'span_inicio']) + 3
    i2 = [i for i in an.validar_respuestas(A2, paq, 'ENT-') if i['regla'] == 6]
    check(len(i2) >= 1, '(ii-a) span_inicio desplazado (longitud alterada) se DETECTA',
          i2[0]['detalle'] if i2 else 'no detectado')

    # (ii) span_inicio desplazado — variante B: LONGITUD CORRECTA, CONTENIDO DISTINTO.
    # Es el caso critico: si el validador solo comparase longitudes, este pasaria.
    A2b = A.copy()
    A2b.loc[0, 'span_inicio'] = int(A.loc[0, 'span_inicio']) + 3
    A2b.loc[0, 'span_fin'] = int(A.loc[0, 'span_fin']) + 3
    i2b = [i for i in an.validar_respuestas(A2b, paq, 'ENT-') if i['regla'] == 6]
    check(len(i2b) >= 1,
          '(ii-b) ventana desplazada con longitud CORRECTA se DETECTA por comparacion de contenido',
          i2b[0]['detalle'] if i2b else 'NO DETECTADO')
    check(any('!= span_textual' in i['detalle'] for i in i2b),
          'La deteccion viene de comparar texto[ini:fin] con span_textual, no de la longitud',
          str([i['detalle'] for i in i2b]))
    # control: la longitud si coincide, luego solo el contenido puede delatarlo
    check(int(A2b.loc[0, 'span_fin']) - int(A2b.loc[0, 'span_inicio']) == len(str(A2b.loc[0, 'span_textual'])),
          'En (ii-b) la longitud coincide: el chequeo de longitud NO habria bastado')
    # (iii) span_fin incorrecto
    A3 = A.copy()
    A3.loc[0, 'span_fin'] = int(A3.loc[0, 'span_fin']) + 7
    i3 = [i for i in an.validar_respuestas(A3, paq, 'ENT-') if i['regla'] == 6]
    check(len(i3) >= 1, '(iii) span_fin incorrecto se DETECTA', i3[0]['detalle'] if i3 else 'no detectado')
    # offsets fuera de rango
    A3b = A.copy()
    A3b.loc[0, 'span_fin'] = len(T1) + 50
    i3b = [i for i in an.validar_respuestas(A3b, paq, 'ENT-') if i['regla'] == 6]
    check(any('fuera de rango' in i['detalle'] for i in i3b), 'Offsets fuera de rango se DETECTAN')
    # (ix) correferencia asimetrica
    A4 = A.copy()
    A4.loc[3, 'correferencia_con'] = ''
    i4 = [i for i in an.validar_respuestas(A4, paq, 'ENT-') if i['regla'] == 5]
    check(any('ASIMETRICA' in i['detalle'] for i in i4), '(ix) correferencia ASIMETRICA se DETECTA',
          i4[0]['detalle'] if i4 else 'no detectado')
    # (x) confusion correferencia / vinculo_ejecucion
    A5 = A.copy()
    A5.loc[4, 'correferencia_con'] = 'ENT-02-M02'
    A5.loc[5, 'correferencia_con'] = 'ENT-02-M01'
    i5 = [i for i in an.validar_respuestas(A5, paq, 'ENT-') if i['regla'] == 10]
    check(len(i5) >= 1, '(x) misma mencion en vinculo_ejecucion y correferencia_con se DETECTA',
          i5[0]['detalle'] if i5 else 'no detectado')
    # estado_ejecucion en estatus no anunciado
    A6 = A.copy()
    A6.loc[0, 'estado_ejecucion'] = 'ejecutado'
    i6 = [i for i in an.validar_respuestas(A6, paq, 'ENT-') if i['regla'] == 9]
    check(len(i6) >= 1, 'estado_ejecucion fuera de `anunciado` se DETECTA')

    seccion('4. (iv) CADENA REPETIDA Y DESAMBIGUACION POR OFFSETS')
    occ = an.ocurrencias_del_span(A, paq)
    check(occ.iloc[1] >= 2, f'La cadena {REPE!r} aparece varias veces en el documento',
          f'{occ.iloc[1]} ocurrencias')
    check(T1[P2:P2 + len(REPE)] == REPE and P2 != P1,
          'Los offsets identifican la SEGUNDA ocurrencia, no la primera', f'P1={P1}, P2={P2}')
    # si se buscara por cadena se tomaria P1: se demuestra que seria otra posicion
    check(T1.find(REPE) == P1, 'Buscar la cadena habria devuelto la PRIMERA ocurrencia (P1)',
          f'find={T1.find(REPE)} vs anotado={P2}')

    seccion('5. EMPAREJAMIENTO POR OFFSETS + ASIGNACION HUNGARA')
    pares, sinA, sinB = an.emparejar_por_offsets(A, B)
    check(len(pares) >= 1, '(v) spans parcialmente solapados se emparejan', f'{len(pares)} pares')
    dparesA = {p[0] for p in pares}
    check('ENT-01-M01' in dparesA, 'A-M01 queda emparejada')
    # (vi) una mencion de A frente a DOS candidatas de B: debe haber competencia real
    a1 = (int(A.set_index('mencion_id').loc['ENT-01-M01', 'span_inicio']),
          int(A.set_index('mencion_id').loc['ENT-01-M01', 'span_fin']))
    cands = []
    for mid in ['ENT-01-M01', 'ENT-01-M02']:
        bi = int(B.set_index('mencion_id').loc[mid, 'span_inicio'])
        bf = int(B.set_index('mencion_id').loc[mid, 'span_fin'])
        s = an._solape(a1, (bi, bf))
        if s > 0:
            cands.append((mid, s))
    check(len(cands) == 2, '(vi) A-M01 tiene DOS candidatas de B con solape > 0 (competencia real)',
          str(cands))
    asignA = [p for p in pares if p[0] == 'ENT-01-M01']
    check(len(asignA) == 1, '(vi) el hungaro asigna exactamente 1 de las 2 candidatas',
          str(asignA))
    mejor = max(cands, key=lambda c: c[1])[0]
    check(asignA and asignA[0][1] == mejor,
          '(vi) elige la candidata de mayor solape, no la primera', f'elegida={asignA[0][1] if asignA else None}, mayor solape={mejor}')
    usadosB = [p[1] for p in pares]
    check(len(usadosB) == len(set(usadosB)), 'Ninguna mencion de B se usa dos veces')
    check(all(s > 0 for *_, s in pares), 'Todo par emparejado tiene solape > 0')
    # el criterio p50 debe ser mas estricto o igual
    pares50, _, _ = an.emparejar_por_offsets(A, B, criterio='p50')
    check(len(pares50) <= len(pares), 'El criterio >=50% empareja <= que el criterio >=1 caracter',
          f'{len(pares50)} vs {len(pares)}')
    check(not any(str(m).endswith('-M00') for m in list(dparesA) + usadosB),
          '(vii) las filas -M00 NO entran en el emparejamiento')

    seccion('6. F1 DE DETECCION')
    f1 = an.f1_deteccion(pares, sinA, sinB)
    check(0.0 <= f1['f1'] <= 1.0, 'F1 en rango [0,1]', str(f1))
    check(f1['emparejadas'] == len(pares), 'Emparejadas coincide con los pares')
    check(f1['total_A'] == len(pares) + len(sinA) and f1['total_B'] == len(pares) + len(sinB),
          'Totales coherentes', f"A={f1['total_A']}, B={f1['total_B']}")
    # simetria: invertir A y B invierte precision y recall
    p2_, sA2, sB2 = an.emparejar_por_offsets(B, A)
    f1b = an.f1_deteccion(p2_, sA2, sB2)
    check(abs(f1b['f1'] - f1['f1']) < 1e-9, 'F1 es simetrico al invertir A y B',
          f"{f1['f1']} vs {f1b['f1']}")

    seccion('7. METRICA NOMINAL DE ATRIBUTOS')
    ea = [A.set_index('mencion_id').loc[p[0], 'estatus_realizativo'] for p in pares]
    eb = [B.set_index('mencion_id').loc[p[1], 'estatus_realizativo'] for p in pares]
    alfa = an.alfa_krippendorff_nominal(list(ea), list(eb))
    check(alfa != alfa or -1.0 <= alfa <= 1.0, 'Alfa nominal calculada sobre emparejadas',
          f'alfa={alfa:.4f} sobre n={len(ea)}' if alfa == alfa else 'nan (sin variacion)')
    check(abs(an.alfa_krippendorff_nominal(['a', 'b', 'a', 'b'], ['a', 'b', 'a', 'b']) - 1.0) < 1e-9,
          'Alfa = 1.0 con acuerdo perfecto')
    des = an.alfa_krippendorff_nominal(['a', 'a', 'b', 'b'], ['b', 'b', 'a', 'a'])
    check(des < 0, 'Alfa < 0 con desacuerdo sistematico', f'{des:.4f}')

    seccion('8. (viii) CIERRE DE CADENAS DE CORREFERENCIA')
    cadA, metaA = an.cerrar_cadenas(A)
    cadB, metaB = an.cerrar_cadenas(B)
    juntas = [c for c in cadA.values() if len(c) > 1]
    check(any({'ENT-01-M03', 'ENT-01-M04'} <= c for c in juntas),
          'La correferencia simetrica produce una cadena de 2', str(juntas))
    check(not any({'ENT-02-M01', 'ENT-02-M02'} <= c for c in cadA.values()),
          '(xi) anuncio y ejecucion quedan en cadenas DISTINTAS')
    check(metaA['pares_declarados'] >= 1, 'Se contabilizan pares declarados', str(metaA))
    # transitividad: A~B, B~C declarados => A~C por cierre, contabilizado aparte
    Tr = pd.DataFrame([
        fila(uid_documento='ENT-01', mencion_id='ENT-01-M01', span_inicio=0, span_fin=5,
             span_textual=T1[0:5], estatus_realizativo='realizado',
             clase_de_acto='accion_colectiva', actor_ejecutor='x', correferencia_con='ENT-01-M02'),
        fila(uid_documento='ENT-01', mencion_id='ENT-01-M02', span_inicio=6, span_fin=11,
             span_textual=T1[6:11], estatus_realizativo='realizado',
             clase_de_acto='accion_colectiva', actor_ejecutor='x',
             correferencia_con='ENT-01-M01;ENT-01-M03'),
        fila(uid_documento='ENT-01', mencion_id='ENT-01-M03', span_inicio=12, span_fin=17,
             span_textual=T1[12:17], estatus_realizativo='realizado',
             clase_de_acto='accion_colectiva', actor_ejecutor='x', correferencia_con='ENT-01-M02'),
    ])
    ct, mt = an.cerrar_cadenas(Tr)
    check(any(len(c) == 3 for c in ct.values()), 'Cierre transitivo une A-B-C en una cadena de 3')
    check(mt['pares_por_transitividad'] == 1,
          'Se reporta 1 par implicado por transitividad y no declarado', str(mt))

    seccion('9. METRICAS DE CORREFERENCIA')
    comunes = {p[0] for p in pares} & set(cadB.keys() and [m for c in cadB.values() for m in c])
    restr = {p[0] for p in pares}
    mc = an.metricas_correferencia(cadA, cadB, restringir=restr)
    for k in ['MUC', 'B3', 'CEAF_phi4', 'LEA']:
        check(k in mc and all(0.0 <= v <= 1.0 for v in mc[k]), f'{k} calculada y en rango', str(mc[k]))
    check('CoNLL_F1' in mc and 0.0 <= mc['CoNLL_F1'] <= 1.0, 'CoNLL F1 calculada', str(mc['CoNLL_F1']))
    esperado = round((mc['MUC'][2] + mc['B3'][2] + mc['CEAF_phi4'][2]) / 3, 4)
    check(abs(mc['CoNLL_F1'] - esperado) < 1e-6, 'CoNLL F1 = media de MUC, B3 y CEAF-phi4')
    ident = an.metricas_correferencia(cadA, cadA)
    check(abs(ident['CoNLL_F1'] - 1.0) < 1e-9, 'CoNLL F1 = 1.0 al comparar una particion consigo misma',
          str(ident['CoNLL_F1']))
    RESULT.append('     LEA implementada: si. Ningun componente de correferencia queda pendiente.')

    seccion('10. (xii) IDA Y VUELTA DE CSV SIN ALTERAR EL TEXTO')
    TMP.mkdir(parents=True, exist_ok=True)
    especial = 'Acentos: áéíóúñÑ — comillas «guillemets» y "dobles" y \'simples\'\n' \
               'Salto de linea y   espacios    multiples\tTAB y punto y coma; interno'
    Z = pd.DataFrame([fila(uid_documento='ENT-01', mencion_id='ENT-01-M01', span_inicio=0,
                           span_fin=len(especial), span_textual=especial,
                           estatus_realizativo='realizado', clase_de_acto='accion_colectiva',
                           actor_ejecutor='Ñuñoa «tildes»', nota='FIXTURE TECNICO unicode')])
    ruta = TMP / 'roundtrip.csv'
    Z.to_csv(ruta, index=False, encoding='utf-8')
    Z2 = pd.read_csv(ruta, encoding='utf-8', keep_default_na=False, dtype=str)
    leido = Z2.loc[0, 'span_textual']
    check(leido == especial, 'span_textual sobrevive ida y vuelta byte a byte',
          f'len {len(leido)} vs {len(especial)}')
    check('\n' in leido and '\t' in leido, 'Se preservan salto de linea y tabulador')
    check('«' in leido and '"' in leido and "'" in leido, 'Se preservan comillas de tres tipos')
    check('   ' in leido, 'Se preservan espacios multiples')
    check(Z2.loc[0, 'actor_ejecutor'] == 'Ñuñoa «tildes»', 'Se preserva Unicode en otras columnas')
    check(list(Z2.columns) == an.COLS_RESP, 'El orden de columnas sobrevive', f'{len(Z2.columns)}')

    seccion('11. LOS FIXTURES NO CONTAMINAN EL EXPERIMENTO')
    for f in ['RESPUESTAS_ANOTADOR_A.csv', 'RESPUESTAS_ANOTADOR_B.csv',
              'RESPUESTAS_ENTRENAMIENTO_A.csv', 'RESPUESTAS_ENTRENAMIENTO_B.csv']:
        p = LOCAL / f
        if p.exists():
            check(len(pd.read_csv(p)) == 0, f'{f} sigue con CERO filas')
    check(TMP.name.startswith('_fixtures'), 'Los fixtures viven en carpeta propia y aparte', str(TMP))
    check(not (AQUI / 'tests' / 'fixtures.csv').exists(),
          'No se escriben fixtures en el arbol versionado')
    return 1 if FALLOS else 0


if __name__ == '__main__':
    try:
        rc = main()
    except Exception as e:  # noqa: BLE001
        import traceback
        RESULT.append('')
        RESULT.append('=== EXCEPCION NO CONTROLADA ===')
        RESULT.append(traceback.format_exc())
        FALLOS += 1
        rc = 1
    RESULT.append('')
    RESULT.append('=== RESULTADO ===')
    n = len([l for l in RESULT if l.startswith('[')])
    RESULT.append(f'Comprobaciones: {n} | Fallos: {FALLOS}')
    RESULT.append('INTEGRACION OK' if FALLOS == 0 else 'INTEGRACION FALLIDA')
    texto = '\n'.join(RESULT)
    (AQUI / 'RESULTADO_PRUEBA_INTEGRACION.txt').write_text(texto, encoding='utf-8')
    sys.stdout.reconfigure(encoding='utf-8')
    print(texto)
    sys.exit(rc)

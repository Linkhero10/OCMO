# -*- coding: utf-8 -*-
"""Auditoria final determinista previa al congelamiento del mini-piloto.

Verifica, sin juicio y sin aleatoriedad, las condiciones que deben cumplirse
antes de autorizar la anotacion. Devuelve codigo 0 solo si TODAS pasan.
"""
import pandas as pd, hashlib, sys, io
from pathlib import Path

AQUI = Path(__file__).resolve().parent.parent
LOCAL = AQUI / '_local_no_versionar'
REPO = AQUI / 'paquetes'
out, fallos = [], 0


def check(cond, etiqueta, detalle=''):
    global fallos
    if not cond:
        fallos += 1
    out.append(f'[{"OK  " if cond else "FALLA"}] {etiqueta}' + (f' — {detalle}' if detalle else ''))


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


out.append('=== A. EQUIVALENCIA DOCUMENTAL ENTRE PAQUETES A Y B ===')
mapa = pd.read_csv(LOCAL / 'MAPA_CEGAMIENTO_PRIVADO.csv')
A = pd.read_csv(LOCAL / 'PAQUETE_ANOTADOR_A.csv')
B = pd.read_csv(LOCAL / 'PAQUETE_ANOTADOR_B.csv')

check(len(mapa) == 30, 'El mapa secreto documento->UID_A->UID_B existe y tiene 30 filas', f'{len(mapa)} filas')
check(mapa.id.nunique() == 30 and mapa.uid_A.nunique() == 30 and mapa.uid_B.nunique() == 30,
      'El mapa es biyectivo en las tres columnas')
check(set(A.uid_documento) == set(mapa.uid_A), 'El paquete A contiene exactamente los uid_A del mapa')
check(set(B.uid_documento) == set(mapa.uid_B), 'El paquete B contiene exactamente los uid_B del mapa')

a, b = A.set_index('uid_documento'), B.set_index('uid_documento')
def h(s):
    return hashlib.sha256(str(s).encode()).hexdigest()


ig = sum(1 for _, r in mapa.iterrows()
         if h(a.loc[r.uid_A, 'texto_completo']) == h(b.loc[r.uid_B, 'texto_completo']))
check(ig == 30, 'MISMOS 30 DOCUMENTOS: texto identico por SHA-256 en los 30 pares', f'{ig}/30')
tit = sum(1 for _, r in mapa.iterrows() if a.loc[r.uid_A, 'titulo'] == b.loc[r.uid_B, 'titulo'])
fec = sum(1 for _, r in mapa.iterrows() if a.loc[r.uid_A, 'fecha_publicacion'] == b.loc[r.uid_B, 'fecha_publicacion'])
check(tit == 30 and fec == 30, 'Titulo y fecha de publicacion coinciden en los 30 pares', f'titulos {tit}/30, fechas {fec}/30')
check(not (set(A.uid_documento) & set(B.uid_documento)), 'Los identificadores ciegos de A y B son disjuntos')
oA = [mapa.set_index('uid_A').loc[u, 'id'] for u in A.uid_documento]
oB = [mapa.set_index('uid_B').loc[u, 'id'] for u in B.uid_documento]
coinc = sum(1 for x, y in zip(oA, oB) if x == y)
check(coinc == 0, 'El orden difiere: ninguna posicion coincide entre A y B', f'{coinc}/30 coincidencias')

out.append('')
out.append('=== B. NO FILTRACION ===')
PROH = ['id', 'url', 'URL_Directa', 'content_hash', 'caso', 'llm_', 'geo_']
for n in ['PAQUETE_ANOTADOR_A_SIN_TEXTO.csv', 'PAQUETE_ANOTADOR_B_SIN_TEXTO.csv']:
    cols = pd.read_csv(REPO / n, nrows=0).columns.tolist()
    mal = [c for c in cols if any(c == p or c.startswith(p) for p in PROH)]
    check(not mal, f'{n} sin columnas prohibidas', str(mal))
for n in ['PAQUETE_ANOTADOR_A.csv', 'PAQUETE_ANOTADOR_B.csv']:
    cols = pd.read_csv(LOCAL / n, nrows=0).columns.tolist()
    mal = [c for c in cols if any(c == p or c.startswith(p) for p in PROH)]
    check(not mal, f'{n} (local, con texto) sin columnas prohibidas', str(mal))
m = pd.read_csv(AQUI / 'MUESTRA_MINIPILOTO.csv')
check(not any(c in m.columns for c in ['id', 'titulo', 'texto_completo', 'fecha_iso', 'dominio_fuente']),
      'MUESTRA_MINIPILOTO.csv sin identificadores ni texto', str(list(m.columns)[:6]))
for n in ['RESPUESTAS_ANOTADOR_A_PLANTILLA.csv', 'RESPUESTAS_ANOTADOR_B_PLANTILLA.csv',
          'REGISTRO_TIEMPOS_A_PLANTILLA.csv', 'REGISTRO_TIEMPOS_B_PLANTILLA.csv']:
    check(len(pd.read_csv(REPO / n)) == 0, f'{n} sin filas de datos')
for n in ['RESPUESTAS_ANOTADOR_A.csv', 'RESPUESTAS_ANOTADOR_B.csv']:
    check(len(pd.read_csv(LOCAL / n)) == 0, f'{n} (local) sin filas: NO se ha anotado nada')

out.append('')
out.append('=== C. ESQUEMA DE RESPUESTAS ===')
ESPERADO = ['uid_documento', 'mencion_id', 'span_textual', 'estatus_realizativo', 'clase_de_acto',
            'acto_compuesto', 'modalidades', 'actor_ejecutor', 'actor_destinatario',
            'objeto_institucional', 'objeto_territorial', 'fecha_acto', 'precision_temporal',
            'estado_ejecucion', 'vinculo_ejecucion', 'evidencia_textual', 'confianza',
            'correferencia_con', 'nota']
for quien in ['A', 'B']:
    cols = pd.read_csv(REPO / f'RESPUESTAS_ANOTADOR_{quien}_PLANTILLA.csv', nrows=0).columns.tolist()
    check(cols == ESPERADO, f'Esquema de respuestas {quien} completo y en orden ({len(ESPERADO)} campos)',
          f'{len(cols)} campos')
    t = pd.read_csv(LOCAL / f'REGISTRO_TIEMPOS_{quien}.csv')
    check(len(t) == 30 and list(t.columns) == ['uid_documento', 'bloque', 'minutos', 'observacion'],
          f'Registro de tiempos {quien} precargado con 30 documentos', f'{len(t)} filas')

out.append('')
out.append('=== D. COHERENCIA CODEBOOK <-> ESQUEMA ===')
cb = (AQUI / 'CODEBOOK_ACTOS_V1.md').read_text(encoding='utf-8')
for v in ['realizado', 'anunciado', 'retrospectivo', 'proyectado_por_tercero',
          'estado_o_consecuencia', 'discurso_sin_acto']:
    check(f'`{v}`' in cb, f'estatus `{v}` definido en el codebook')
for v in ['decision_institucional', 'procedimiento_administrativo', 'accion_judicial',
          'accion_colectiva', 'accion_discursiva_formal', 'acto_de_mercado_o_corporativo',
          'instancia_participativa', 'INDECIDIBLE', 'SIN_ACTO']:
    check(f'`{v}`' in cb, f'clase `{v}` definida en el codebook')
check('ACTO_COMPUESTO' in cb and 'acto_compuesto' in cb, 'ACTO_COMPUESTO definido en el codebook')
check('estado_ejecucion' in cb and 'vinculo_ejecucion' in cb, 'Campos del anuncio definidos en el codebook')
check('relación narrativa' in cb, 'Retrospectividad definida por relación narrativa')
check('60 días' not in cb.split('## 2. ')[1].split('## 2.1')[0],
      'El umbral de 60 dias ya NO aparece como criterio en la tabla de estatus')
check('v1.1' in cb, 'Codebook marcado como v1.1')

out.append('')
out.append('=== E. COMPOSICION DE LA MUESTRA ===')
check(len(m) == 30, 'La muestra tiene 30 documentos', f'{len(m)}')
check(m.caso.value_counts().to_dict() == {'DOMINGA': 10, 'BOCAMINA': 10, 'QUINTERO': 10},
      '10 documentos por caso', str(m.caso.value_counts().to_dict()))
EJES = ['multi_accion', 'sin_proyecto', 'anuncio', 'retrospectivo', 'decision_inst',
        'protesta_denuncia', 'fecha_explicita', 'sin_fecha_explicita', 'texto_corto', 'texto_largo']
vac = [e for e in EJES if m[e].sum() == 0]
check(not vac, 'Los 10 ejes de dificultad tienen al menos un documento', str(vac))

out.append('')
out.append('=== RESULTADO ===')
out.append(f'Comprobaciones: {len([l for l in out if l.startswith("[")])} | Fallos: {fallos}')
out.append('APTO PARA CONGELAR' if fallos == 0 else 'NO APTO — corregir antes de congelar')

texto = '\n'.join(out)
(AQUI / 'AUDITORIA_FINAL.txt').write_text(texto, encoding='utf-8')
print(texto)
sys.exit(0 if fallos == 0 else 1)

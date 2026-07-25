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
ESPERADO = ['uid_documento', 'mencion_id', 'span_inicio', 'span_fin', 'span_textual',
            'estatus_realizativo', 'clase_de_acto',
            'acto_compuesto', 'modalidades', 'actor_ejecutor', 'actor_destinatario',
            'objeto_institucional', 'objeto_territorial', 'fecha_acto', 'precision_temporal',
            'estado_ejecucion', 'vinculo_ejecucion', 'evidencia_textual', 'confianza',
            'correferencia_con', 'nota']
N_CAMPOS = len(ESPERADO)
for quien in ['A', 'B']:
    cols = pd.read_csv(REPO / f'RESPUESTAS_ANOTADOR_{quien}_PLANTILLA.csv', nrows=0).columns.tolist()
    check(cols == ESPERADO, f'Esquema de respuestas {quien} completo y en orden ({N_CAMPOS} campos)',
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
check('v1.2' in cb, 'Codebook marcado como v1.2')

out.append('')
out.append('')
out.append('=== D2. VERSION v1.2 EN ENCABEZADO Y CIERRE ===')
check(cb.splitlines()[0].strip().endswith('v1.2'), 'Encabezado del codebook declara v1.2',
      cb.splitlines()[0][:70])
cierre = cb.split('## 9. Versionado')[-1]
check('`v1.2`' in cierre, 'Seccion 9 (cierre) declara v1.2')
check('Este archivo es `v1`.' not in cb, 'No queda la afirmacion "Este archivo es v1"')
for f, etq in [('DECISIONES_CONGELADAS.md', 'decisiones'), ('README.md', 'README')]:
    check('v1.2' in (AQUI / f).read_text(encoding='utf-8'), f'{etq} menciona v1.2')

out.append('')
out.append('=== D3. USO RESIDUAL DE 60 DIAS COMO CRITERIO ===')
# En el codebook, los 60 dias solo pueden aparecer como bandera descriptiva, nunca como umbral
malas = ['umbral de 60', 'mas de 60 dias a la publicacion', 'más de **60 días**']
for _mala in malas:
    check(_mala not in cb, f'El codebook no usa "{_mala}" como criterio')
tabla_estatus = cb.split('## 2. `estatus_realizativo`')[1].split('## 2.1')[0]
check('60' not in tabla_estatus, 'La tabla de estatus no menciona 60 dias')
check('bandera' in cb and 'dias_acto_publicacion' in cb,
      'Los 60 dias figuran solo como bandera sobre variable derivada')
for f in ['PLAN_ANALISIS_FIABILIDAD.md', 'CRITERIOS_GO_NO_GO.md', 'ESQUEMA_RESULTADOS.md']:
    txt = (AQUI / f).read_text(encoding='utf-8')
    check('umbral de 60' not in txt, f'{f} no usa 60 dias como umbral')

out.append('')
out.append('=== D4. OFFSETS: EXISTENCIA Y VALIDACION ===')
check('span_inicio' in cb and 'span_fin' in cb, 'Offsets definidos en el codebook')
check('inclusivo' in cb and 'exclusivo' in cb, 'Convencion inicio inclusivo / fin exclusivo declarada')
esq = (AQUI / 'ESQUEMA_RESULTADOS.md').read_text(encoding='utf-8')
for req in ['texto_completo[span_inicio:span_fin] == span_textual', 'dentro de rango',
            'inequ']:
    check(req.lower() in esq.lower(), f'Esquema exige validacion: {req}')
plan = (AQUI / 'PLAN_ANALISIS_FIABILIDAD.md').read_text(encoding='utf-8')
check('sobre los offsets' in plan and 'nunca buscando la cadena' in plan,
      'El emparejamiento se calcula sobre offsets, no por busqueda de cadena')
check('h' + 'ungaro' in plan.lower().replace('ú', 'u'), 'Se declara el emparejamiento hungaro')
ins = (AQUI / 'INSTRUCCIONES_ANOTADORES.md').read_text(encoding='utf-8')
check('span_inicio' in ins and 'span_fin' in ins, 'Instrucciones explican como obtener los offsets')

out.append('')
out.append('=== D5. ENTRENAMIENTO FUERA DE MUESTRA ===')
check((AQUI / 'FASE_ENTRENAMIENTO.md').exists(), 'Existe FASE_ENTRENAMIENTO.md')
check((AQUI / 'MUESTRA_ENTRENAMIENTO.csv').exists(), 'Existe MUESTRA_ENTRENAMIENTO.csv')
ent = pd.read_csv(AQUI / 'MUESTRA_ENTRENAMIENTO.csv')
check(3 <= len(ent) <= 5, f'Entre 3 y 5 documentos de entrenamiento', f'{len(ent)}')
entp = pd.read_csv(LOCAL / 'PAQUETE_ENTRENAMIENTO.csv')
tent = set(entp['texto_completo'].astype(str))
teval = set(A['texto_completo'].astype(str)) | set(B['texto_completo'].astype(str))
check(not (tent & teval), 'NINGUN documento de entrenamiento esta en la muestra evaluada')
check(len(set(entp['uid_documento'])) == len(entp), 'uid de entrenamiento unicos')
for quien in ['A', 'B']:
    check(len(pd.read_csv(LOCAL / f'RESPUESTAS_ENTRENAMIENTO_{quien}.csv')) == 0,
          f'Respuestas de entrenamiento {quien} vacias')
fe = (AQUI / 'FASE_ENTRENAMIENTO.md').read_text(encoding='utf-8')
for req in ['Excluida por completo de las métricas', 'confirmación de comprensión', 'por separado']:
    check(req.lower() in fe.lower(), f'Fase de entrenamiento declara: {req}')

out.append('')
out.append('=== D6. PROHIBICION DE LLM Y GLOSARIO ===')
check((AQUI / 'GLOSARIO_SIGLAS.md').exists(), 'Existe GLOSARIO_SIGLAS.md')
glo = (AQUI / 'GLOSARIO_SIGLAS.md').read_text(encoding='utf-8')
for sig in ['RCA', 'SEA', 'SMA', 'SEIA', 'CEOL', 'Comité de Ministros', 'Convenio 169']:
    check(sig in glo, f'Glosario incluye {sig}')
check('Prohibido el uso de LLM, sin excepciones' in ins, 'Instrucciones prohiben LLM sin excepciones')
check('tampoco para consultar el significado de una sigla' in ins,
      'La prohibicion cubre explicitamente la consulta de siglas')
check('No busque en internet' in ins, 'Prohibida la busqueda web')

out.append('')
out.append('=== D7. CONSISTENCIA DE LISTAS DE MATERIALES ===')
mat = (AQUI / 'MATERIALES_POR_DESTINO.md').read_text(encoding='utf-8')
rme = (AQUI / 'README.md').read_text(encoding='utf-8')
check('cuatro archivos propios' in rme.lower() or 'Cuatro archivos propios' in mat,
      'README y materiales coinciden en "cuatro propios"')
for f in ['PAQUETE_ANOTADOR_X.csv', 'RESPUESTAS_ANOTADOR_X.csv', 'REGISTRO_TIEMPOS_X.csv',
          'BITACORA_ANOTADOR_X.md']:
    check(f in mat, f'Materiales lista el archivo propio {f}')
for f in ['CODEBOOK_ACTOS_V1.md', 'GLOSARIO_SIGLAS.md', 'INSTRUCCIONES_ANOTADORES.md',
          'FASE_ENTRENAMIENTO.md']:
    check(f in mat, f'Materiales lista el archivo comun {f}')
check('REGISTRO_TIEMPOS_X.csv' in ins or 'REGISTRO_TIEMPOS_X.csv' in ins.replace('_X', '_X'),
      'Instrucciones incluyen el registro de tiempos')
for est in ['Insumo local inmutable', 'Plantilla congelada', 'Copia de trabajo', 'Resultado sellado']:
    check(est in mat, f'Materiales distingue el estado: {est}')

out.append('')
out.append('=== D8. COHERENCIA CRITERIOS <-> PLAN DE ANALISIS ===')
cri = (AQUI / 'CRITERIOS_GO_NO_GO.md').read_text(encoding='utf-8')
for u in ['0,75', '0,67', '0,80', '0,70', '0,65']:
    check(u in cri, f'Criterios declara el umbral {u}')
check('exploratorio' in plan.lower() and 'NO CONFIRMATORIO' in plan,
      'El plan marca la transitividad como exploratoria')
check('transitiv' not in cri.lower(), 'Los criterios NO incluyen la transitividad como puerta')
check('menciones **emparejadas**' in plan, 'El plan declara que los estratos usan menciones emparejadas')
check('n ≥ 10' in plan and 'no evaluable' in plan.lower(),
      'El plan define n>=10 y el caso no evaluable')
check('no sentencia' in cri, 'Los criterios declaran que un nivel C detiene pero no sentencia')
check('invalidación conceptual inequívoca' in cri,
      'Los criterios exigen invalidacion conceptual inequivoca para el abandono definitivo')
for comp in ['P1', 'P2', 'P3', 'P4', 'P5', 'P6']:
    check(comp in cri, f'Criterios declara la puerta {comp}')

out.append('=== E. COMPOSICION DE LA MUESTRA ===')
check(len(m) == 30, 'La muestra tiene 30 documentos', f'{len(m)}')
check(m.caso.value_counts().to_dict() == {'DOMINGA': 10, 'BOCAMINA': 10, 'QUINTERO': 10},
      '10 documentos por caso', str(m.caso.value_counts().to_dict()))
EJES = ['multi_accion', 'sin_proyecto', 'anuncio', 'retrospectivo', 'decision_inst',
        'protesta_denuncia', 'fecha_explicita', 'sin_fecha_explicita', 'texto_corto', 'texto_largo']
vac = [e for e in EJES if m[e].sum() == 0]
check(not vac, 'Los 10 ejes de dificultad tienen al menos un documento', str(vac))

out.append('')
out.append('')
out.append('=== F. PRUEBA DE INTEGRACION DE EXTREMO A EXTREMO ===')
import subprocess
_test = AQUI / 'tests' / 'test_integracion_minipiloto.py'
check(_test.exists(), 'Existe tests/test_integracion_minipiloto.py')
if _test.exists():
    _r = subprocess.run([sys.executable, str(_test)], capture_output=True, text=True,
                        encoding='utf-8', errors='replace', cwd=str(AQUI))
    check(_r.returncode == 0, 'La prueba de integracion termina con codigo 0',
          f'returncode={_r.returncode}')
    _res = AQUI / 'RESULTADO_PRUEBA_INTEGRACION.txt'
    check(_res.exists(), 'Se escribio RESULTADO_PRUEBA_INTEGRACION.txt')
    if _res.exists():
        _txt = _res.read_text(encoding='utf-8')
        check('INTEGRACION OK' in _txt, 'El resultado declara INTEGRACION OK')
        check('Fallos: 0' in _txt, 'La prueba de integracion no reporta fallos')
        import re as _re
        _m = _re.search(r'Comprobaciones: (\d+)', _txt)
        check(_m is not None and int(_m.group(1)) >= 50,
              'La prueba ejecuta al menos 50 comprobaciones',
              _m.group(1) if _m else 'no encontrado')
        for _c in ['VALIDADOR', 'HUNGARA', 'F1 DE DETECCION', 'METRICA NOMINAL',
                   'CIERRE DE CADENAS', 'METRICAS DE CORREFERENCIA', 'IDA Y VUELTA DE CSV']:
            check(_c in _txt, f'La prueba cubre el componente: {_c}')
        check('LEA implementada: si' in _txt,
              'Se declara el estado de LEA (ningun componente pendiente)')
# los fixtures tecnicos no deben quedar en el arbol versionado
check(not list((AQUI / 'tests').glob('*.csv')), 'No hay fixtures CSV en tests/ (arbol versionado)')

out.append('=== RESULTADO ===')
out.append(f'Comprobaciones: {len([l for l in out if l.startswith("[")])} | Fallos: {fallos}')
out.append('APTO PARA CONGELAR' if fallos == 0 else 'NO APTO — corregir antes de congelar')

texto = '\n'.join(out)
(AQUI / 'AUDITORIA_FINAL.txt').write_text(texto, encoding='utf-8')
print(texto)
sys.exit(0 if fallos == 0 else 1)

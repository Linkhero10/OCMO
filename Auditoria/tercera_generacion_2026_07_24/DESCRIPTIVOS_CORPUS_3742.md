# Estadísticos descriptivos — base 3.742

Filas: 3742   Columnas: 77
Archivo: `06_base_actual_fusionada_3742_incluidas.csv`

## 1. Distribución temporal

| Año | n | % | % acum |
|---:|---:|---:|---:|
| 2000 | 1 | 0.0 | 0.0 |
| 2004 | 1 | 0.0 | 0.1 |
| 2006 | 1 | 0.0 | 0.1 |
| 2007 | 1 | 0.0 | 0.1 |
| 2008 | 3 | 0.1 | 0.2 |
| 2009 | 9 | 0.2 | 0.4 |
| 2010 | 13 | 0.3 | 0.8 |
| 2011 | 40 | 1.1 | 1.8 |
| 2012 | 33 | 0.9 | 2.7 |
| 2013 | 43 | 1.1 | 3.9 |
| 2014 | 67 | 1.8 | 5.7 |
| 2015 | 82 | 2.2 | 7.9 |
| 2016 | 73 | 2.0 | 9.8 |
| 2017 | 92 | 2.5 | 12.3 |
| 2018 | 178 | 4.8 | 17.0 |
| 2019 | 204 | 5.5 | 22.5 |
| 2020 | 211 | 5.6 | 28.1 |
| 2021 | 239 | 6.4 | 34.5 |
| 2022 | 405 | 10.8 | 45.3 |
| 2023 | 401 | 10.7 | 56.0 |
| 2024 | 599 | 16.0 | 72.0 |
| 2025 | 919 | 24.6 | 96.6 |
| 2026 | 110 | 2.9 | 99.5 |
| sin fecha | 17 | | |

- Mediana del año: **2023**
- Rango intercuartílico: 2020–2025
- Anterior a 2018: **459 (12.3 %)**
- 2022 en adelante: **2434 (65.0 %)**

- Meses sin ningún documento entre 2011-01 y 2026-12: **14 de 192**
  - Últimos meses vacíos: 2012-01, 2012-07, 2026-03, 2026-04, 2026-05, 2026-06, 2026-07, 2026-08, 2026-09, 2026-10, 2026-11, 2026-12

## 2. Medios

- Dominios distintos: **350**
- Sin dominio registrado: **1106 (29.6 %)**
- Concentración entre los identificados: top-3 = 20.4 %, top-10 = 42.0 %, top-20 = 55.8 %
- Índice Herfindahl sobre medios identificados: **0.0252** (equivalente a ~40 medios efectivos)

| Medio | n | % de identificados |
|---|---:|---:|
| www.terram.cl | 223 | 8.5 |
| www.latercera.com | 168 | 6.4 |
| www.biobiochile.cl | 146 | 5.5 |
| www.elciudadano.com | 142 | 5.4 |
| www.elmostrador.cl | 93 | 3.5 |
| www.reporteminero.cl | 83 | 3.1 |
| www.nuevamineria.com | 78 | 3.0 |
| resumen.cl | 61 | 2.3 |
| eldesconcierto.cl | 61 | 2.3 |
| www.df.cl | 53 | 2.0 |
| radio.uchile.cl | 51 | 1.9 |
| interferencia.cl | 44 | 1.7 |
| www.cooperativa.cl | 43 | 1.6 |
| portal.sma.gob.cl | 36 | 1.4 |
| radiojgm.uchile.cl | 36 | 1.4 |

### 2.1 ¿El crecimiento del corpus es más medios o más notas por medio?

| Año | docs | medios distintos | docs/medio |
|---:|---:|---:|---:|
| 2011 | 22 | 12 | 1.83 |
| 2012 | 16 | 10 | 1.6 |
| 2013 | 22 | 13 | 1.69 |
| 2014 | 24 | 11 | 2.18 |
| 2015 | 52 | 21 | 2.48 |
| 2016 | 53 | 22 | 2.41 |
| 2017 | 59 | 26 | 2.27 |
| 2018 | 117 | 44 | 2.66 |
| 2019 | 131 | 59 | 2.22 |
| 2020 | 149 | 66 | 2.26 |
| 2021 | 137 | 69 | 1.99 |
| 2022 | 305 | 107 | 2.85 |
| 2023 | 291 | 104 | 2.8 |
| 2024 | 434 | 111 | 3.91 |
| 2025 | 693 | 192 | 3.61 |
| 2026 | 110 | 67 | 1.64 |

## 3. Señales del proceso de recuperación (test de sesgo del instrumento)

**Metodo_Resolucion** — 1570 no nulos, 1 valores distintos
  - `nan`: 2172
  - `gnewsdecoder`: 1570

**Estado_Procesamiento** — 466 no nulos, 1 valores distintos
  - `nan`: 3276
  - `exitoso`: 466

**Error_Tipo** — 0 no nulos, 0 valores distintos
  - `nan`: 3742

**HTTP_Status** — 0 no nulos, 0 valores distintos
  - `nan`: 3742

**periodo_scraping** — 1570 no nulos, 1 valores distintos
  - `nan`: 2172
  - `historico_completo`: 1570

**source_run** — 3742 no nulos, 2 valores distintos
  - `old`: 2172
  - `new_calibrated`: 1570

**status** — 2172 no nulos, 1 valores distintos
  - `enriched`: 2172
  - `nan`: 1570

### 3.1 Calidad del texto recuperado por tramo (proxy de link rot)

| tramo     |    n |   mediana_chars |   pct_corto |   pct_sin_dominio |
|:----------|-----:|----------------:|------------:|------------------:|
| 2000-2011 |   69 |            3534 |         4.3 |              39.1 |
| 2012-2015 |  225 |            3208 |         3.1 |              49.3 |
| 2016-2018 |  343 |            3471 |         2   |              33.2 |
| 2019-2021 |  654 |            4215 |         2.9 |              36.2 |
| 2022-2024 | 1405 |            3844 |         2   |              26.7 |
| 2025-2026 | 1029 |            3705 |         1.7 |              22   |

## 4. Texto

- Longitud de `contenido_completo`: mín 3, p25 2490, mediana 3750, p75 6199, p95 15088, máx 32767
- Documentos con <300 caracteres: 62 (1.7 %)
- Documentos exactamente en 32.767 (tope de celda Excel): **21**
- Títulos normalizados únicos: 3676 → **66 duplicados de título**
- `content_hash`: no nulos **1570**, únicos entre no nulos **1570**, **duplicados reales 0**, nulos 2172
- `Hash_Contenido`: no nulos **466**, únicos entre no nulos **464**, **duplicados reales 2**, nulos 3276
  (nota: contar los nulos como un valor repetido produce una cifra de duplicación falsa; la duplicación real del corpus se mide por título normalizado)

### 4.1 Corrupción de codificación

| Columna | U+FFFD (pérdida irreversible) | `Ã` (doble codificación, reparable) |
|---|---:|---:|
| `contenido_completo` | 0 (0.0 %) | 349 |
| `titulo` | 0 (0.0 %) | 7 |
| `llm_summary` | 0 (0.0 %) | 6 |
| `llm_project_name` | 0 (0.0 %) | 9 |
| `llm_contentious_action_type` | 0 (0.0 %) | 5 |
| `llm_main_conflict_place_name` | 0 (0.0 %) | 4 |
| `llm_demandant_actor_name` | 0 (0.0 %) | 15 |
| `llm_demanded_actor_name` | 0 (0.0 %) | 13 |

## 5. Cobertura de los campos extraídos por LLM

| Campo | Cobertura | Valores distintos |
|---|---:|---:|
| `llm_include` | 100.0 % | 1 |
| `llm_contentious_action_present` | 100.0 % | 1 |
| `llm_contentious_action_type` | 100.0 % | 1913 |
| `llm_conflict_type` | 100.0 % | 2588 |
| `llm_sectors` | 100.0 % | 344 |
| `llm_transition_link_type` | 100.0 % | 3 |
| `llm_project_name` | 79.7 % | 1538 |
| `llm_main_conflict_place_name` | 98.5 % | 865 |
| `llm_main_conflict_place_type` | 98.5 % | 33 |
| `llm_main_conflict_place_role` | 98.5 % | 10 |
| `llm_demandant_actor_name` | 99.0 % | 2636 |
| `llm_demandant_actor_type` | 99.9 % | 1156 |
| `llm_demanded_actor_name` | 98.6 % | 2313 |
| `llm_demanded_actor_type` | 99.9 % | 927 |
| `geo_comuna` | 52.8 % | 158 |
| `geo_provincia` | 54.3 % | 55 |
| `geo_region` | 57.3 % | 16 |
| `llm_confidence` | 100.0 % | 6 |

- `llm_requires_manual_review` = True: 235
- `llm_confidence`: mediana 0.90, p10 0.90, mín 0.80

## 6. Acción contenciosa, conflicto y sectores

**`llm_contentious_action_type` no es una variable categórica.** Escalera de recuentos, explicitada para que las tres cifras que circulan sean reconciliables:

| Nivel de normalización | Valores distintos |
|---|---:|
| A. Crudo, cadena exacta, sensible a mayúsculas | **1913** |
| B. + `astype(str)` (no cambia: hay 0 nulos) | 1913 |
| C. + `strip` + `lower` | **1832** |
| D. + reparación de doble codificación | **1829** |

- Valores que aparecen **una sola vez**: 1536 (84.0 % de los valores)
- Palabras por valor: mediana 3, máximo 14
- **Celdas multivaluadas** (contienen coma, punto y coma, barra, pipe, «y» o «e»): **1356 (36.2 % del corpus)**
- Átomos distintos al descomponer las celdas multivaluadas: **1510**
- Ejemplos de celda multivaluada: «protesta, huelga de hambre, corte de ruta»; «denuncia pública y reclamación judicial»; «sancion ambiental, denuncia publica»

**[INF]** Un campo con >1.800 valores libres, del que más de un tercio de las celdas contiene varias acciones a la vez, no es una categoría: es una lista comprimida en un string. Es evidencia interna del corpus de que la relación documento→acto es de muchos a muchos, y de que el esquema de una fila por documento no puede representarla.

La tabla siguiente muestra los valores más frecuentes; nótese que la categoría modal cubre menos del 5 % del corpus.

| Tipo de acción | n | % |
|---|---:|---:|
| recurso judicial | 172 | 4.6 |
| denuncia | 146 | 3.9 |
| protesta | 108 | 2.9 |
| declaracion publica | 81 | 2.2 |
| reclamacion | 76 | 2.0 |
| recurso de protección | 74 | 2.0 |
| reclamacion formal | 60 | 1.6 |
| denuncia pública | 54 | 1.4 |
| demanda | 42 | 1.1 |
| declaracion publica de rechazo | 38 | 1.0 |
| demanda judicial | 35 | 0.9 |
| sancion | 34 | 0.9 |
| reclamación judicial | 34 | 0.9 |
| denuncia formal | 33 | 0.9 |
| rechazo formal | 32 | 0.9 |
| aprobación ambiental | 31 | 0.8 |
| recurso de reclamación | 27 | 0.7 |
| reclamacion judicial | 24 | 0.6 |
| consulta indígena | 24 | 0.6 |
| reclamación formal | 22 | 0.6 |

**`llm_contentious_action_present`:** {'True': 3742}

Categorías distintas de `llm_conflict_type`: **2473**

| Tipo de conflicto | n |
|---|---:|
| contaminación ambiental | 59 |
| impacto ambiental y social | 50 |
| contaminación atmosférica | 47 |
| contaminación y salud pública | 36 |
| impacto ambiental | 32 |
| oposición a proyecto hidroeléctrico | 30 |
| cierre de industria contaminante | 27 |
| permisos ambientales | 21 |
| minería de litio y derechos indígenas | 20 |
| evaluación ambiental de proyecto | 20 |
| descarbonización | 20 |
| contaminación | 19 |
| conflicto socioambiental | 19 |
| incumplimiento ambiental | 17 |
| aprobación de proyecto | 14 |

## 7. Actores

**Tipo de actor demandante** (1047 categorías)

| Tipo | n | % |
|---|---:|---:|
| empresa | 407 | 10.9 |
| comunidad | 339 | 9.1 |
| comunidad indígena | 259 | 6.9 |
| ong | 180 | 4.8 |
| institución estatal | 149 | 4.0 |
| comunidad indigena | 96 | 2.6 |
| municipio | 90 | 2.4 |
| institucion estatal | 76 | 2.0 |
| organización territorial | 57 | 1.5 |
| pueblo indigena | 55 | 1.5 |

**Tipo de actor demandado** (814 categorías)

| Tipo | n | % |
|---|---:|---:|
| empresa | 1060 | 28.3 |
| proyecto | 199 | 5.3 |
| institución estatal | 166 | 4.4 |
| empresa y proyecto | 129 | 3.4 |
| autoridad | 115 | 3.1 |
| institucion estatal | 85 | 2.3 |
| empresa|proyecto | 71 | 1.9 |
| empresa estatal | 65 | 1.7 |
| ministerio | 59 | 1.6 |
| empresa/proyecto | 58 | 1.5 |

**Nombres de actor demandante:** 2535 strings distintos sobre 3705 no vacíos (razón 1.46 docs por nombre)
  - Top: superintendencia del medio ambiente sma (91); consejo de pueblos atacamenos (39); greenpeace (36); gobierno de chile (35); codelco (34); consejo de pueblos atacamenos cpa (28); superintendencia del medio ambiente (21); superintendencia de medio ambiente sma (21); consejo de defensa del estado cde (20); fundacion terram (19)

**Nombres de actor demandado:** 2205 strings distintos sobre 3691 no vacíos (razón 1.67 docs por nombre)
  - Top: servicio de evaluacion ambiental sea (82); codelco (74); minera los pelambres (58); comite de ministros (42); enap (41); superintendencia del medio ambiente sma (38); aes gener (35); andes iron (32); barrick gold (32); gobierno de chile (28)

- Documentos cuyo **actor demandado es de tipo estatal/institucional**: **1187 (31.7 %)**
  (relevante: si el Estado es demandado universal, la díada contenciosa genera un hub y componentes gigantes)

## 8. Territorio

| Tipo de lugar | n | % |
|---|---:|---:|
| locality | 1110 | 29.7 |
| commune | 852 | 22.8 |
| salar | 472 | 12.6 |
| river | 258 | 6.9 |
| region | 233 | 6.2 |
| other | 215 | 5.7 |
| protected_area | 74 | 2.0 |
| bay | 72 | 1.9 |
| nan | 55 | 1.5 |
| wetland | 54 | 1.4 |
| thermoelectric | 51 | 1.4 |
| mine | 45 | 1.2 |
| industrial_facility | 39 | 1.0 |
| coastal_area | 37 | 1.0 |
| company_facility | 28 | 0.7 |

- `geo_region`: 16 valores distintos, cobertura 57.3 %
- `geo_provincia`: 55 valores distintos, cobertura 54.3 %
- `geo_comuna`: 158 valores distintos, cobertura 52.8 %

| Región | n | % |
|---|---:|---:|
| Región de Antofagasta | 605 | 16.2 |
| Región de Valparaíso | 462 | 12.3 |
| Región del Bío-Bío | 237 | 6.3 |
| Región de Atacama | 180 | 4.8 |
| Región de Magallanes y de la Antártica Chilena | 176 | 4.7 |
| Región Metropolitana de Santiago | 168 | 4.5 |
| Región de Los Lagos | 72 | 1.9 |
| Región de Coquimbo | 66 | 1.8 |
| Región de La Araucanía | 63 | 1.7 |
| Región de Los Ríos | 38 | 1.0 |
| Región de Tarapacá | 21 | 0.6 |
| Región del Maule | 16 | 0.4 |

- `geo_method`: {'nan': 3717, 'lookup_kw': 19, 'lookup_kw_clean': 6}

## 9. Nombre de proyecto: la clave de identidad

- Cobertura: **79.7 %** (2981 documentos)
- Claves distintas: **1409**
- Claves con un solo documento: **1071 (76.0 % de las claves)**
- Claves con ≥10 documentos: 37 (cubren 959 docs, 25.6 % del corpus)
- Tamaño: mediana 1, media 2.12, máx 124
- Gini de la distribución de tamaños: **0.482**

| Claves curadas | Docs con proyecto cubiertos | % del corpus completo |
|---:|---:|---:|
| 10 | 585 | 15.6 |
| 25 | 833 | 22.3 |
| 50 | 1065 | 28.5 |
| 100 | 1335 | 35.7 |
| 200 | 1634 | 43.7 |
| 400 | 1972 | 52.7 |
| 600 | 2172 | 58.0 |
| 1000 | 2572 | 68.7 |
| 1409 | 2981 | 79.7 |

### 9.1 Cobertura del nombre de proyecto por tramo temporal

| tramo     |    n |   con_proyecto_% |
|:----------|-----:|-----------------:|
| 2000-2011 |   69 |             76.8 |
| 2012-2015 |  225 |             89.8 |
| 2016-2018 |  343 |             80.5 |
| 2019-2021 |  654 |             77.8 |
| 2022-2024 | 1405 |             79.6 |
| 2025-2026 | 1029 |             78.7 |

## 10. La ausencia de proyecto no es aleatoria

Documentos sin nombre de proyecto: **761 (20.3 %)**

**Tipo de lugar** (categorías con n≥40, ordenadas por tasa de ausencia)

| Categoría | sin proyecto | n |
|---|---:|---:|
| nan | 65.5 % | 55 |
| bay | 47.2 % | 72 |
| salar | 30.3 % | 472 |
| locality | 25.9 % | 1110 |
| region | 21.0 % | 233 |
| commune | 14.7 % | 852 |
| river | 13.6 % | 258 |
| wetland | 13.0 % | 54 |
| other | 10.2 % | 215 |
| mine | 4.4 % | 45 |

**Acción contenciosa** (categorías con n≥40, ordenadas por tasa de ausencia)

| Categoría | sin proyecto | n |
|---|---:|---:|
| declaracion publica | 29.6 % | 81 |
| denuncia pública | 29.6 % | 54 |
| recurso de protección | 28.4 % | 74 |
| denuncia | 28.1 % | 146 |
| protesta | 22.2 % | 108 |
| recurso judicial | 17.4 % | 172 |
| demanda | 14.3 % | 42 |
| reclamacion formal | 6.7 % | 60 |
| reclamacion | 6.6 % | 76 |

**Tipo de conflicto** (categorías con n≥40, ordenadas por tasa de ausencia)

| Categoría | sin proyecto | n |
|---|---:|---:|
| contaminación atmosférica | 44.7 % | 47 |
| contaminación ambiental | 40.7 % | 59 |
| impacto ambiental y social | 4.0 % | 50 |

**Tipo de demandante** (categorías con n≥40, ordenadas por tasa de ausencia)

| Categoría | sin proyecto | n |
|---|---:|---:|
| institución estatal | 29.5 % | 149 |
| institucion estatal | 25.0 % | 76 |
| autoridad | 24.4 % | 41 |
| organización territorial | 21.1 % | 57 |
| comunidad indígena | 19.7 % | 259 |
| ong | 18.9 % | 180 |
| comunidad indigena | 18.8 % | 96 |
| comunidad | 18.6 % | 339 |
| municipio | 15.6 % | 90 |
| sindicato | 13.7 % | 51 |

- Independencia entre tipo de lugar y ausencia de proyecto: χ²(15) = 244.3, p = 1.89e-43, V de Cramér = **0.260**
- Independencia entre acción contenciosa y ausencia de proyecto: χ²(18) = 81.9, p = 3.94e-10, V de Cramér = **0.284**

## 11. Anclaje institucional disponible en el texto

| Referente institucional | docs | % |
|---|---:|---:|
| SEA / SEIA / evaluación ambiental | 1386 | 37.0 |
| RCA (mención) | 631 | 16.9 |
| RCA con número | 91 | 2.4 |
| EIA o DIA | 590 | 15.8 |
| SMA / Superintendencia | 521 | 13.9 |
| Tribunal Ambiental | 606 | 16.2 |
| Comité de Ministros | 267 | 7.1 |
| Corte Suprema | 446 | 11.9 |
| Rol de causa | 60 | 1.6 |
| Consulta indígena / Convenio 169 | 340 | 9.1 |
| Ley numerada (20.xxx / 21.xxx) | 78 | 2.1 |


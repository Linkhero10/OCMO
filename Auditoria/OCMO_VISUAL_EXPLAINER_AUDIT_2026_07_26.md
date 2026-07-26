# Auditoría del explicador visual OCMO

**Artefacto:** `Productos/prototipo_visual_ocmo/index.html`  
**Tipo:** producto explicativo autónomo, no output del modelo.  
**Datos reales procesados:** ninguno.

## Qué representa

El HTML hace visible la arquitectura prevista sobre la base documentada de
3.742 noticias: preservación de filas, L0 de eventos narrados, L1 como log
centrado en objetos, L2 con vistas institucional y contenciosa, L3 de anclaje
externo y L4 de estados con canal de observación. Incluye el nombre correcto de
la extensión BERTopic histórica: `OmegaEvolve-F/S`.

## Guardas verificadas

- `SIMULACIÓN CON DATOS FICTICIOS` aparece persistentemente.
- Proyecto, territorio, actores, documentos, eventos y relaciones son ficticios.
- No se lee, copia ni modifica el corpus.
- No existe llamada de red ni dependencia externa.
- OCMO no se presenta como modelo terminado ni como ganador empírico.
- La matriz separa tópicos, trackers temporales, trayectorias documentales y
  arquitectura centrada en objetos.
- El tablero de madurez declara que solo L0 está instrumentado y que L1-L4 no
  tienen pipeline real.

## Verificación ejecutada

`python -m unittest Productos/prototipo_visual_ocmo/tests/test_prototype.py -v`
terminó con 8 pruebas y 0 fallos.

Playwright comprobó:

- escritorio `1440x900` y móvil `390x844`;
- navegación de las cuatro vistas;
- reproducción automática hasta L4 (`Recorrido completo`);
- `scrollWidth == clientWidth` en la aplicación;
- 0 errores y 0 advertencias de consola después de añadir favicon local vacío;
- tabla comparativa desplazable dentro de su contenedor en móvil.

Capturas preservadas en
`Productos/prototipo_visual_ocmo/output/playwright/`.

## Límite metodológico

El prototipo responde qué se espera construir, no si OCMO funciona. La próxima
evidencia sigue siendo la adjudicación independiente de L0 y el contraste con
baselines. Ninguna animación sustituye esa puerta.

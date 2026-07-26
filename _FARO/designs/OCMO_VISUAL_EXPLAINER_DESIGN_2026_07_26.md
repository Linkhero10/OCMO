# Diseño del explicador visual OCMO

## Propósito

Hacer visible qué recibiría OCMO desde la base actual, qué transformaciones
pretende realizar, qué productos entregaría y cuánto de esa arquitectura existe
hoy. El artefacto explica una visión verificable; no simula resultados reales ni
presenta el pipeline L0-L4 como implementado.

## Forma

Un `index.html` autocontenido, abrible sin servidor, con cuatro vistas:

1. **Recorrido:** seis noticias ficticias atraviesan entrada, L0, L1, L2, L3 y
   L4 mediante una animación controlable.
2. **Resultado esperado:** expediente navegable con cronología, grafo de objetos,
   vistas institucional/contenciosa, territorio, evidencia y abstención.
3. **Comparación:** BERTopic, FASTopic, RollingBERT, RollingLDA/TTTA,
   OmegaRollingLDA v4, OTVMF, OmegaEvolve-F/S, FTD, HEBRA y OCMO comparados por
   unidad, temporalidad, salida, fortaleza y límite.
4. **Estado real:** distingue `implementado`, `probado sintéticamente`,
   `diseñado` y `bloqueado`, con la v1.3.1 limitada a L0.

## Datos

El panel de entrada muestra el universo canónico documentado de 3.742 noticias y
columnas reales seleccionadas de la capa CSV equivalente: `id`, `titulo`,
`fecha_publicacion`, `contenido_completo`, `llm_project_name`, actores, tipo de
conflicto y geografía. Todos los documentos, actores, lugares, eventos, scores y
conteos de la demostración son ficticios y llevan una marca persistente.

## Interacción y estilo

- Aplicación de trabajo, no landing page.
- Navegación por pestañas y selector L0-L4.
- Botones reproducir, pausar, reiniciar y avance manual.
- Animaciones de flujo, coasignación y cambio de vista; se respeta
  `prefers-reduced-motion`.
- Paleta clara de grafito, azul petróleo, verde, amarillo y rojo; ningún color
  por sí solo comunica estado.
- Diseño responsive sin dependencias ni llamadas de red.

## Guardas

- La etiqueta `SIMULACIÓN CON DATOS FICTICIOS` permanece visible.
- OCMO se describe como arquitectura centrada en objetos, no como modelo de
  tópicos ya entrenado.
- No se muestran métricas ficticias de superioridad.
- La comparación separa unidades no conmensurables y no declara ganador.
- El HTML no lee, copia ni modifica la base del proyecto.

## Verificación

Un test estático comprueba las diez familias comparadas, las cinco capas, la
marca ficticia y la ausencia de recursos de red. Playwright verifica escritorio
y móvil, navegación, animación, ausencia de overflow y errores JavaScript.

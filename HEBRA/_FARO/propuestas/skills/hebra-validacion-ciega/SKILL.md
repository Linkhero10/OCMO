# Validacion Ciega Por Diseno, No Por Disciplina

*(Propuesta local extraida de HEBRA/FTD, 2026-07-25. Candidata a promocion global.
Ver `D:\FARO_GLOBAL\docs\skill_promotion_policy.md`.)*

Usar al construir cualquier instrumento de adjudicacion ciega: muestras humanas,
paneles de revision, comparacion de sistemas.

## Contexto obligatorio

1. El artefacto que se va a adjudicar y su esquema completo de columnas.
2. Que archivos estan publicados junto a el.
3. Quien adjudica y a que tiene acceso.

## Reglas aprendidas por fallo

1. **El cegamiento debe ser propiedad del artefacto, no de la disciplina del
   adjudicador.** Si la hoja ciega lleva identificadores reales y el archivo de
   asignaciones esta publicado en el mismo paquete, el adjudicador *podria* cruzar
   ambos: la ceguera depende de que no lo haga. Eliminar la columna, no confiar.
2. **Nunca pidas al adjudicador ciego una etiqueta que exija conocer el mecanismo
   del sistema.** Una etiqueta asi no se emite nunca, y su ausencia parece un
   resultado. Separa la pregunta normativa de la de verificacion y deriva el
   diagnostico despues, en la integracion.
3. **La unidad de la pregunta debe ser la unidad del fenomeno.** Si la abstencion
   es por documento, no preguntes por pares: habra pares donde ambos abstuvieron y
   la pregunta no tendra respuesta posible.
4. **Iguala el material entre condiciones.** Comparar dos sistemas con 1.000 y
   6.000 caracteres por documento confunde la calidad de adjudicacion con la
   cantidad de texto.
5. **Ruta de salida unica por adjudicador y por corrida.** Un intento fallido que
   deja un archivo obliga al siguiente a leerlo antes de sobrescribir, y rompe el
   cegamiento sin que nadie lo decida.
6. **Nunca uses como variable independiente una bandera que el propio adjudicador
   se auto-asigno.** Es circular, y el orden de las reglas puede hacer que una
   categoria no pueda salir jamas.
7. **Un mapa de desanonimizacion en repositorio publico deja de ser secreto para
   siempre.** No lo versiones; si ya ocurrio, declara que ese mapeo no puede
   reutilizarse en replicas.

## Salida minima

- artefacto ciego sin ninguna columna que permita reidentificar;
- lista explicita de archivos ABIERTOS y CERRADOS durante la adjudicacion;
- hash del resultado calculado ANTES de abrir la clave;
- denominadores y cobertura del estrato respecto del universo;
- etiqueta `expert_review_provisional_ai` si adjudico una IA.

## Anti-patrones

- Llamar «evaluadores expertos independientes» a dos modelos de lenguaje.
- Reportar un kappa entre instrumentos distintos como si fueran comparables.
- Derivar una tasa poblacional de un estrato muestreado por conveniencia.

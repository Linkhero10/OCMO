# Prototipo visual OCMO

Abrir `index.html` directamente en un navegador. No necesita servidor,
instalación ni conexión a internet.

## Alcance

El prototipo explica qué pretende construir OCMO sobre la base actual. Los
documentos, actores, proyectos, territorios, eventos y relaciones son ficticios.
El único número de entrada mostrado como contexto real es el universo comparable
documentado de 3.742 noticias; no se cargan ni procesan datos del corpus.

Las cuatro vistas son:

- `Recorrido`: transformación conceptual desde noticias hasta L4.
- `Resultado esperado`: expediente y grafo de objetos demostrativos.
- `Comparación`: diferencias con modelos temáticos, temporales y documentales.
- `Estado real`: separación entre implementación, pruebas sintéticas y diseño.

## Verificación

```powershell
python -m unittest tests\test_prototype.py -v
```

El HTML es un producto explicativo, no un output del modelo ni evidencia de
desempeño.

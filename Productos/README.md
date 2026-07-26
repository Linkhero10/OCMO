# Productos — OCMO

| Producto | Qué es | Estado |
|---|---|---|
| `informe_consolidado/` | El informe de tercera generación con todas las correcciones integradas en el cuerpo. **Es la versión de uso** para reuniones, tesis o envío a terceros | `Confirmado` |

## Qué NO es un producto todavía

- El instrumento del mini-piloto es **Trabajo**, no producto: aún no ha producido
  un resultado.
- No hay modelo, ni pipeline promovido, ni dataset. OCMO es hoy un **diseño
  sellado con su aparato probatorio**, y eso es todo lo que declara ser.

## Trazabilidad de este producto

El informe consolidado se **genera**, no se edita a mano:

```bash
python ../Auditoria/tercera_generacion_2026_07_24/scripts/consolidar.py
```

Aplica 13 anclas verificadas sobre la versión histórica. Si una ancla no coincide
exacta, el script falla en vez de producir un documento silenciosamente distinto.

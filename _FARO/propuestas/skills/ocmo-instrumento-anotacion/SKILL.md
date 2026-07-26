# Instrumento De Anotacion Humana Con Metricas Calculables

*(Propuesta local extraida de OCMO, 2026-07-25. Candidata a promocion global.)*

Usar al disenar cualquier experimento de anotacion humana cuyo resultado deba
sostener una decision metodologica.

## Contexto obligatorio

1. Que decision concreta depende del resultado.
2. Cuantos anotadores hay realmente disponibles.
3. Si el material puede publicarse o es de terceros.

## Flujo

1. **Define la unidad antes que el codebook.** Documento, mencion, evento o par:
   la unidad determina que metricas existen.
2. **Haz calculable la metrica antes de anotar.** Si la deteccion se mide por
   solapamiento, exige offsets de caracter; comparar cadenas no sirve cuando el
   mismo texto aparece dos veces.
3. **Preinscribe metricas, denominadores y umbrales**, y declara que un analisis
   no preinscrito es exploratorio.
4. **Separa componentes.** Deteccion, atributos, temporalidad y correferencia
   fallan por separado: un unico kappa global los esconde.
5. **Entrena antes de medir**, con documentos fuera de la muestra evaluada,
   anotacion individual primero y discusion despues.
6. **Prueba el pipeline con fixtures sinteticos** antes de gastar horas humanas.
7. **Sella por hash** el codebook y el esquema; verifica sobre el blob de Git.

## Reglas duras

- Ningun acuerdo IA-IA cuenta como fiabilidad, y menos si el mismo tipo de modelo
  extrajo los atributos que se juzgan.
- Ninguna media global compensa el fracaso de una categoria sustantivamente
  central: declara cuales lo son **antes** de ver datos.
- Declara los denominadores: «n>=10» debe decir n de que.
- Un estrato sin potencia se declara **no evaluable**, nunca «superado».
- Un resultado terminal detiene y obliga a revisar evidencia; no autoriza una
  conclusion sobre el mundo que la muestra no soporta.

## Prueba de la prueba

Sabotea deliberadamente un componente del validador y comprueba que la suite
falla. Si pasa igual, la suite no prueba lo que dice probar. **Esto encontro un
defecto real en la primera version de OCMO**: los fixtures desplazaban solo el
inicio del span, asi que el error saltaba por longitud y no por contenido.

## Salida minima

- codebook con inclusion, exclusion, ejemplos, contraejemplos y regla de abstencion;
- esquema con validaciones ejecutables;
- criterios go/no-go en tres niveles: exito, revisar instrumento, terminal;
- prueba de integracion que ejecute de verdad, no que busque frases;
- manifiesto de sellado sobre blobs de Git.

# Análisis de Calificaciones — Programación Funcional en Python

Práctica desarrollada para la **Facultad de Ciencias Informáticas**, enfocada en el procesamiento de calificaciones finales de estudiantes bajo el paradigma de programación funcional estricto (sin ciclos `for`/`while` y sin mutación de estructuras originales).

## Conceptos Aplicados

* **Enfoque declarativo:** Se expresa *qué* resultados obtener mediante composición de transformaciones en lugar de iteraciones imperativas.
* **Funciones puras:** `calcular_promedio` y `obtener_estado` dependen exclusivamente de sus argumentos y no generan efectos secundarios.
* **Inmutabilidad:** Los datos base se almacenan en tuplas (`tuple`). Al aplicar bonificaciones (`aplicar_punto_extra`), se crea y devuelve un nuevo diccionario sin alterar los registros originales.
* **Funciones de primera clase y orden superior:** `procesar_estudiante` recibe una función de cálculo (`calculo_elegido`) como parámetro para construir cada acta académica.
* **Herramientas funcionales:**
  * `zip`: Empareja cada estudiante con su tupla de calificaciones.
  * `map` y `lambda`: Transforman los pares en actas, aplican bonificaciones y formatean la salida en consola sin bucles.
  * `filter`: Separa las actas de estudiantes aprobados y reprobados.
  * `reduce`: Acumula notas para calcular promedios y determina el estudiante con mejor rendimiento.

## Ejecución

```bash
python calificaciones_funcional.py
```

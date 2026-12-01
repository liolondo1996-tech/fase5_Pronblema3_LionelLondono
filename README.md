# fase5_Pronblema3_LionelLondono
# Fase 5 – Evaluación Final POA – Problema 3: Reabastecimiento de inventario

**Curso:** Fundamentos de Programación (213022) – UNAD  
**Estudiante:** Lionel Andres Londoño Mejia  
**Lenguaje:** Python 3

## Descripción
Programa que recibe una matriz de inventario con el formato
`[Código, Nombre, Stock actual, Stock mínimo requerido]` y calcula la cantidad exacta
que se debe pedir de cada artículo:

- Si `stock actual < stock mínimo` → se pide `stock mínimo − stock actual`.
- Si `stock actual ≥ stock mínimo` → se pide `0`.

## Estructura
- `problema3_inventario.py`: código fuente (matriz, función `calcular_cantidad_a_pedir` y ciclo `for`).

## Cómo ejecutarlo
python problema3_inventario.py

## Salida esperada
Lista con el nombre de cada artículo y la cantidad a solicitar, más un resumen
(4 artículos a reabastecer y 35 unidades en total con los datos de ejemplo).

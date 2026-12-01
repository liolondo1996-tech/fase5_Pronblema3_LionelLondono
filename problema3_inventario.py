# -*- coding: utf-8 -*-
"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022) - UNAD
Problema 3: Reabastecimiento de inventario

Formato de cada fila de la matriz:
[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
"""

# ---------------------------------------------------------------
# DATOS INICIALES: matriz con 6 artículos (el enunciado pide mínimo 5)
# ---------------------------------------------------------------
inventario = [
    ["A001", "Teclado mecánico", 12, 20],
    ["A002", "Mouse inalámbrico", 35, 30],
    ["A003", "Monitor 24 pulgadas", 4, 10],
    ["A004", "Cable HDMI", 50, 50],
    ["A005", "Disco duro 1TB", 2, 8],
    ["A006", "Memoria USB 64GB", 0, 15],
]

# Posiciones de cada dato dentro de una fila (evita "números mágicos")
COL_CODIGO = 0
COL_NOMBRE = 1
COL_STOCK_ACTUAL = 2
COL_STOCK_MINIMO = 3


# ---------------------------------------------------------------
# MÓDULO (función): calcula la cantidad exacta a pedir de un artículo
# ---------------------------------------------------------------
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Si el stock actual es menor que el mínimo requerido,
    se pide: stock mínimo - stock actual.
    Si el stock actual es mayor o igual al mínimo, se pide 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


# ---------------------------------------------------------------
# PROCEDIMIENTO: recorre la matriz y muestra el informe
# ---------------------------------------------------------------
def mostrar_informe(matriz):
    print("=" * 52)
    print("      INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 52)
    print(f"{'Artículo':<26}{'Cantidad a pedir':>18}")
    print("-" * 52)

    total_a_pedir = 0
    articulos_a_reabastecer = 0

    # Estructura repetitiva: se recorre cada fila (artículo) de la matriz
    for fila in matriz:
        nombre = fila[COL_NOMBRE]
        stock_actual = fila[COL_STOCK_ACTUAL]
        stock_minimo = fila[COL_STOCK_MINIMO]

        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<26}{cantidad:>18}")

        total_a_pedir += cantidad
        if cantidad > 0:
            articulos_a_reabastecer += 1

    print("-" * 52)
    print(f"Artículos que requieren reabastecimiento: {articulos_a_reabastecer}")
    print(f"Total de unidades a solicitar: {total_a_pedir}")
    print("=" * 52)


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------
if __name__ == "__main__":
    mostrar_informe(inventario)

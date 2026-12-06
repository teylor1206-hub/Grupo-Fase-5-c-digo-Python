# -*- coding: utf-8 -*-
"""
Fase 5 - Evaluación Final POA
Problema: Herramienta de reabastecimiento de inventario.

Se dispone de una matriz con el formato:
[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]

El programa determina, para cada artículo, la cantidad exacta que se debe
pedir para alcanzar el stock mínimo requerido.
"""

# Índices de las columnas de la matriz (constantes)
COL_CODIGO = 0
COL_NOMBRE = 1
COL_STOCK_ACTUAL = 2
COL_STOCK_MINIMO = 3

# Matriz de inventario con al menos 5 artículos
inventario = [
    ["A001", "Tornillos 1/4",       120, 200],
    ["A002", "Tuercas 1/4",         350, 300],
    ["A003", "Arandelas planas",     45, 100],
    ["A004", "Brocas de 6 mm",       10,  10],
    ["A005", "Cinta aislante",        8,  25],
    ["A006", "Guantes de seguridad", 30,  20],
]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Retorna la cantidad exacta a pedir de un artículo.

    - Si el stock actual es menor que el stock mínimo:
      cantidad = stock mínimo - stock actual
    - Si el stock actual es mayor o igual al stock mínimo:
      cantidad = 0
    """
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


def generar_lista_pedidos(matriz):
    """Recorre la matriz y construye una lista con [nombre, cantidad a pedir]."""
    lista_pedidos = []
    for fila in matriz:
        nombre = fila[COL_NOMBRE]
        cantidad = calcular_cantidad_a_pedir(fila[COL_STOCK_ACTUAL],
                                             fila[COL_STOCK_MINIMO])
        lista_pedidos.append([nombre, cantidad])
    return lista_pedidos


def mostrar_inventario(matriz):
    """Muestra la matriz de inventario en forma de tabla."""
    print("=" * 66)
    print("INVENTARIO ACTUAL".center(66))
    print("=" * 66)
    print(f"{'Código':<8}{'Artículo':<24}{'Stock actual':>15}{'Stock mínimo':>15}")
    print("-" * 66)
    for fila in matriz:
        print(f"{fila[COL_CODIGO]:<8}{fila[COL_NOMBRE]:<24}"
              f"{fila[COL_STOCK_ACTUAL]:>15}{fila[COL_STOCK_MINIMO]:>15}")
    print()


def mostrar_lista_pedidos(lista_pedidos):
    """Muestra el nombre de cada artículo y la cantidad exacta a solicitar."""
    print("=" * 66)
    print("LISTA DE REABASTECIMIENTO".center(66))
    print("=" * 66)
    print(f"{'Artículo':<32}{'Cantidad a pedir':>20}")
    print("-" * 66)
    total = 0
    for nombre, cantidad in lista_pedidos:
        print(f"{nombre:<32}{cantidad:>20}")
        total += cantidad
    print("-" * 66)
    print(f"{'Total de unidades a pedir':<32}{total:>20}")
    print()


def main():
    mostrar_inventario(inventario)
    lista_pedidos = generar_lista_pedidos(inventario)
    mostrar_lista_pedidos(lista_pedidos)


if __name__ == "__main__":
    main()

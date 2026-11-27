# Matriz de inventario:
# [codigo, nombre, stock_actual, stock_minimo_requerido]
INVENTARIO = [
    ["A001", "Arroz", 8, 15],
    ["A002", "Leche", 20, 12],
    ["A003", "Aceite", 5, 10],
    ["A004", "Azucar", 18, 18],
    ["A005", "Frijoles", 6, 14],
    ["A006", "Cafe", 25, 20],
]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Calcula las unidades exactas necesarias para alcanzar el stock minimo."""

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_reposicion(inventario):
    """Muestra el nombre y la cantidad a solicitar de cada articulo."""

    print("\n========================================")
    print("       ARTICULOS POR REABASTECER")
    print("========================================")

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = int(articulo[2])
        stock_minimo = int(articulo[3])

        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre}: {cantidad} unidades")

    print("========================================")


mostrar_reposicion(INVENTARIO)
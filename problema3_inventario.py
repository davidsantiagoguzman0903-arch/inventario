# Problema 3 - Control de inventario y reabastecimiento
# Curso: Fundamentos de Programacion - UNAD
# Fase 5 - Evaluacion Final POA

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Calcula las unidades necesarias para alcanzar el stock minimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_informe(inventario):
    """Recorre la matriz y presenta la cantidad que debe solicitarse."""
    print("\nINFORME DE REABASTECIMIENTO")
    print("-" * 58)
    print(f"{'Codigo':<10}{'Articulo':<22}{'Stock actual':>13}{'Cantidad a pedir':>16}")
    print("-" * 58)

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"{codigo:<10}{nombre:<22}{stock_actual:>13}{cantidad:>16}")

    print("-" * 58)


def main():
    # Matriz: [codigo, nombre, stock actual, stock minimo requerido]
    inventario = [
        ["A001", "Teclado", 12, 10],
        ["A002", "Mouse", 5, 15],
        ["A003", "Monitor", 8, 8],
        ["A004", "Memoria USB", 3, 12],
        ["A005", "Disco SSD", 9, 14],
        ["A006", "Audifonos", 20, 10]
    ]

    mostrar_informe(inventario)


if __name__ == "__main__":
    main()

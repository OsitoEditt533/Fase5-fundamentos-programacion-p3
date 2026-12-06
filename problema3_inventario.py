# Curso: Fundamentos de Programacion (213022_2204)
# Actividad: Fase 5 - Evaluacion Final POA
# Problema 3: Control de reabastecimiento de inventario

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_reporte_reabastecimiento(inventario):
    print("=" * 62)
    print("       REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 62)
    print(f"{'Codigo':<10} {'Articulo':<20} {'Actual':<8} {'Minimo':<8} {'A pedir':<8}")
    print("-" * 62)

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{codigo:<10} {nombre:<20} {stock_actual:<8} {stock_minimo:<8} {cantidad_pedir:<8}")

    print("=" * 62)


def main():
    inventario_tienda = [
        ["ART-001", "Camisa Casual", 12, 10],
        ["ART-002", "Pantalon Denim", 4, 10],
        ["ART-003", "Zapatos Urbanos", 3, 8],
        ["ART-004", "Chaqueta Lona", 6, 6],
        ["ART-005", "Cinturon Cuero", 0, 5],
        ["ART-006", "Medias Deportivas", 15, 12],
    ]
    generar_reporte_reabastecimiento(inventario_tienda)


if __name__ == "__main__":
    main()

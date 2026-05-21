# Matriz de artículos
# [Código, Nombre, Stock Actual, Stock Mínimo]

inventario = [
    {"codigo": 101, "nombre": "Teclado", "stock_actual": 12, "stock_minimo": 5},
    {"codigo": 102, "nombre": "Mouse", "stock_actual": 3, "stock_minimo": 10},
    {"codigo": 103, "nombre": "Monitor", "stock_actual": 2, "stock_minimo": 6},
    {"codigo": 104, "nombre": "Impresora", "stock_actual": 8, "stock_minimo": 8},
    {"codigo": 105, "nombre": "USB", "stock_actual": 1, "stock_minimo": 4}
]

# Función para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Función para clasificar prioridad
def clasificar_prioridad(stock_actual):

    if stock_actual < 5:
        prioridad = "Alta"
    elif stock_actual >= 5 and stock_actual < 10:
        prioridad = "Media"
    else:
        prioridad = "Baja"
    return prioridad

# Función para generar informe
def generar_informe_inventario(data):

    print("LISTA DE PEDIDOS")
    print("---------------------------------------------")

    for item in data:

        nombre = item['nombre']
        stock_actual = item['stock_actual']
        stock_minimo = item['stock_minimo']

        try:

            cantidad_a_pedir = calcular_pedido(
                stock_actual,
                stock_minimo
            )

            prioridad_pedido = clasificar_prioridad(stock_actual)

            print(
                f"Producto: {nombre} | "
                f"Prioridad: {prioridad_pedido} | "
                f"Cantidad a pedir: {cantidad_a_pedir}"
            )

        except Exception as e:
            print(f"Error procesando {nombre}: {e}")

# Ejecutar informe
generar_informe_inventario(inventario)



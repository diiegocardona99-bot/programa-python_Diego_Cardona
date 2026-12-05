# =========================================================
# Trabajo Final - Fase 5: Evaluacion Final POA
# Curso: Fundamentos de Programacion - UNAD
# Problema 3: Reabastecimiento de inventario y stock de articulos
# =========================================================

# Funcion para calcular cuanto hay que pedir de cada articulo
def calcular_cantidad_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        pedir = stock_minimo - stock_actual
        return pedir
    else:
        return 0


# Matriz con los articulos [Codigo, Nombre, Stock actual, Stock minimo]
inventario = [
    ["ART001", "Teclado Mecanico", 4, 10],
    ["ART002", "Mouse Optico", 15, 12],
    ["ART003", "Monitor 24 pulgadas", 2, 5],
    ["ART004", "Cable HDMI", 8, 8],
    ["ART005", "Auriculares", 1, 6],
    ["ART006", "Camara Web", 3, 4]
]

# Encabezado del reporte en consola
print("============================================================")
print("       REPORTE DE INVENTARIO Y REABASTECIMIENTO")
print("============================================================")
print("Codigo    | Articulo             | Actual | Minimo | A Pedir")
print("------------------------------------------------------------")

total_pedir = 0

# Recorremos la matriz articulo por articulo
for fila in inventario:
    codigo = fila[0]
    nombre = fila[1]
    actual = fila[2]
    minimo = fila[3]

    # Llamamos a la funcion para calcular el pedido
    cantidad = calcular_cantidad_pedir(actual, minimo)

    if cantidad > 0:
        total_pedir = total_pedir + 1

    print(f"{codigo:9} | {nombre:20} | {actual:<6} | {minimo:<6} | {cantidad}")

print("============================================================")
print(f"Total de articulos que necesitan reabastecimiento: {total_pedir}")
print("============================================================")
#==================================================================================
# Nombre del estudiante: Maria Yaneth Parra 
# Grupo: 216
# Programa: Ingenieria Electronica
# Codigo Fuente: autoria propia
#==================================================================================

# 1. FUNCIÓN (Módulo que calcula cuánto pedir por cada artículo)
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual <stock_minimo:
        cantidad_a_pedir=stock_minimo-stock_actual
    else:
        cantidad_a_pedir=0
    return cantidad_a_pedir

# 2. DATOS INICIALES (Matriz con 5 artículos)
# Formato: [Código, Nombre, Stock actual, Stock mínimo]
inventario= [
    ["A001", "Bomba de drenaje", 4, 10],
    ["A002", "Valvula de agua", 15, 15],
    ["A003", "Presostato", 2, 5],
    ["A004", "Termostato", 20, 12],
    ["A005", "Amortiguador", 3, 8]
]

# 3. PROCESO Y SALIDA (Recorremos la matriz y mostramos resultados)
print("---REPORTE DE ABASTECIMIENTO DE INVENTARIO---")

for articulo in inventario:
    nombre = articulo[1] # Columna 1: Nombre del articulo
    stock_actual = articulo[2] # Columna 2: Stock actual
    stock_minimo = articulo[3] # Columna 3: Stock mínimo

    #Llamamos a la función para que haga el cálculo
    pedir = calcular_pedido(stock_actual, stock_minimo)

    print(f"Articulo: {nombre} Cantidad a solicitar: {pedir} unidades")
    


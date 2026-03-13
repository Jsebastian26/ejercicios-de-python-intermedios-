agotado = 0
stock_bajo = 0
stock_normal = 0

# Registrar 10 productos
for i in range(10):
    print(f"\nProducto {i+1}")
    nombre = input("Nombre del producto: ")
    cantidad = int(input("Cantidad disponible: "))
    
    # Clasificar stock
    if cantidad == 0:
        nivel = "agotado"
        agotado += 1
    elif 1 <= cantidad <= 5:
        nivel = "stock bajo"
        stock_bajo += 1
    else:
        nivel = "stock normal"
        stock_normal += 1
    
    print(f"{nombre} - {nivel}")

# Resultados finales
print("\n--- RESUMEN ---")
print(f"Productos agotados: {agotado}")
print(f"Productos con stock bajo: {stock_bajo}")
print(f"Productos con stock normal: {stock_normal}")
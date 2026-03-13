ventas_alimento = 0
ventas_juguete = 0
ventas_accesorio = 0


for i in range(10):
    print("\nVenta", i + 1)
    
    categoria = input("Ingrese categoría (alimento/juguete/accesorio): ").lower()
    valor = float(input("Ingrese valor de la compra: "))
    
    if categoria == "alimento":
        ventas_alimento += valor
    elif categoria == "juguete":
        ventas_juguete += valor
    elif categoria == "accesorio":
        ventas_accesorio += valor
    else:
        print("Categoría no válida, venta ignorada")


print("\n--- RESULTADOS ---")
print("Ventas en alimento:", ventas_alimento)
print("Ventas en juguete:", ventas_juguete)
print("Ventas en accesorio:", ventas_accesorio)


max_venta = max(ventas_alimento, ventas_juguete, ventas_accesorio)

if max_venta == ventas_alimento:
    categoria_max = "alimento"
elif max_venta == ventas_juguete:
    categoria_max = "juguete"
else:
    categoria_max = "accesorio"

print("Categoría que generó más dinero:", categoria_max, "con", max_venta)
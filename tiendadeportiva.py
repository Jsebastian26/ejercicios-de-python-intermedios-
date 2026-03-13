contador = 0

for i in range(6):
    precio = float(input("Ingrese el precio del producto deportivo: "))

    if precio > 100000:
        contador += 1

print("Cantidad de productos que cuestan más de 100000:", contador)
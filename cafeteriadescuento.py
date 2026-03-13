cafe = 4000
capuchino = 7000
pastel = 6000

total_dia = 0
opcion = ""

while opcion != "salir":

    print("\n--- CAFETERÍA ---")
    print("1. Café - 4000")
    print("2. Capuchino - 7000")
    print("3. Pastel - 6000")
    print("Escriba 'fin' para terminar pedido")
    print("Escriba 'salir' para cerrar el día")

    total_cliente = 0
    opcion = input("Seleccione producto: ")

    while opcion != "fin" and opcion != "salir":

        if opcion == "1":
            total_cliente += cafe
        elif opcion == "2":
            total_cliente += capuchino
        elif opcion == "3":
            total_cliente += pastel
        else:
            print("Opción no válida")

        opcion = input("Seleccione otro producto: ")

    if opcion == "salir":
        break

    # Descuento
    if total_cliente > 20000:
        total_cliente = total_cliente * 0.9
        print("Se aplicó 10% de descuento")

    print("Total cliente:", total_cliente)

    total_dia += total_cliente

print("\nTotal acumulado del día:", total_dia)
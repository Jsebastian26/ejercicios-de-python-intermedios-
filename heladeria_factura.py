total_vendido = 0
clientes = 0

cont_cono = 0
cont_vaso = 0
cont_banana = 0

opcion = "si"

while opcion == "si":

    print("Productos:")
    print("1. Cono = 3000")
    print("2. Vaso = 4000")
    print("3. Banana Split = 9000")

    producto = int(input("Ingrese el número del producto: "))
    cantidad = int(input("Ingrese la cantidad: "))

    if producto == 1:
        precio = 3000
        cont_cono += cantidad
    elif producto == 2:
        precio = 4000
        cont_vaso += cantidad
    elif producto == 3:
        precio = 9000
        cont_banana += cantidad
    else:
        print("Producto no válido")
        opcion = input("¿Desea registrar otro cliente? (si/no): ").lower()
        continue

    total = precio * cantidad
    print("Total del cliente:", total)

    total_vendido += total
    clientes += 1

    opcion = input("¿Desea registrar otro cliente? (si/no): ").lower()


if cont_cono > cont_vaso and cont_cono > cont_banana:
    mas_pedido = "Cono"
elif cont_vaso > cont_cono and cont_vaso > cont_banana:
    mas_pedido = "Vaso"
else:
    mas_pedido = "Banana Split"

print("\nTotal vendido:", total_vendido)
print("Clientes atendidos:", clientes)
print("Producto más pedido:", mas_pedido)
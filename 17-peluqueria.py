corte = 0
cepillado = 0
tintura = 0


total_dia = 0


for i in range(7):
    print("\nCliente", i + 1)
    
    nombre = input("Ingrese el nombre del cliente: ")
    servicio = input("Servicio (corte/cepillado/tintura): ").lower()
    valor = float(input("Valor pagado: "))
    
    total_dia += valor
    
    if servicio == "corte":
        corte += 1
    elif servicio == "cepillado":
        cepillado += 1
    elif servicio == "tintura":
        tintura += 1
    else:
        print("Servicio no válido, no se cuenta")


print("\n--- RESULTADOS DEL DÍA ---")
print("Total recaudado:", total_dia)
print("Clientes que pidieron corte:", corte)
print("Clientes que pidieron cepillado:", cepillado)
print("Clientes que pidieron tintura:", tintura)


max_servicio = max(corte, cepillado, tintura)

if max_servicio == corte:
    servicio_mas = "corte"
elif max_servicio == cepillado:
    servicio_mas = "cepillado"
else:
    servicio_mas = "tintura"

print("Servicio más solicitado:", servicio_mas)
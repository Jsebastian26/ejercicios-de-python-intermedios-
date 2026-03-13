capacidad = int(input("Ingrese la capacidad total de la sala: "))


total_personas = 0
ninos = 0
adultos = 0
adultos_mayores = 0


while total_personas < capacidad:
    
    edad = int(input("Ingrese la edad de la persona: "))
    
    total_personas += 1
    
    if edad < 18:
        ninos += 1
    elif edad < 60:
        adultos += 1
    else:
        adultos_mayores += 1


print("\n--- RESULTADOS ---")
print("Total de personas:", total_personas)
print("Niños:", ninos)
print("Adultos:", adultos)
print("Adultos mayores:", adultos_mayores)

if total_personas == capacidad:
    print("La sala se llenó")
else:
    print("La sala no se llenó")
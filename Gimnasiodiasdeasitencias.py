bajo = 0
medio = 0
alto = 0

for i in range(5):
    print("Persona", i + 1)

    nombre = input("Ingrese el nombre: ")
    asistencia = int(input("Días asistidos en la semana: "))
    minutos = int(input("Minutos promedio entrenados por día: "))

    if asistencia < 3:
        print(nombre, "tiene bajo compromiso")
        bajo += 1
    elif asistencia >= 3 and asistencia <= 4:
        print(nombre, "tiene compromiso medio")
        medio += 1
    else:
        print(nombre, "tiene compromiso alto")
        alto += 1

print("\nRESULTADOS")
print("Personas con bajo compromiso:", bajo)
print("Personas con compromiso medio:", medio)
print("Personas con compromiso alto:", alto)
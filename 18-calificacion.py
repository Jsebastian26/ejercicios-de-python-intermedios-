total_promedios = 0
mejor_promedio = 0
mejor_estudiante = ""

bajo = 0
medio = 0
alto = 0

# Pedir cuántos estudiantes se van a registrar
n = int(input("¿Cuántos estudiantes va a registrar? "))

for i in range(n):
    print(f"\n--- Estudiante {i+1} ---")
    nombre = input("Nombre del estudiante: ")
    
    # Pedir notas
    speaking = float(input("Nota de speaking: "))
    listening = float(int(input("Nota de listening:")))
    reading = float(input("Nota de reading: "))
    
    # Calcular promedio simple
    promedio = (speaking + listening + reading) / 3
    total_promedios += promedio
    
    # Clasificar
    if promedio < 60:
        nivel = "bajo"
        bajo += 1
    elif promedio < 80:
        nivel = "medio"
        medio += 1
    else:
        nivel = "alto"
        alto += 1
    
    print(f"{nombre} - Promedio: {promedio:.2f} - Nivel: {nivel}")
    
    # Actualizar mejor estudiante
    if promedio > mejor_promedio:
        mejor_promedio = promedio
        mejor_estudiante = nombre

# Calcular promedio general
promedio_general = total_promedios / n

# Resultados finales
print("\n--- RESULTADOS DEL GRUPO ---")
print("Promedio general del grupo: {promedio_general:.2f}")
print("Mejor estudiante: {mejor_estudiante} con promedio {mejor_promedio:.2f}")
print("Cantidad de estudiantes nivel bajo: {bajo}")
print("Cantidad de estudiantes nivel medio: {medio}")
print("Cantidad de estudiantes nivel alto: {alto}")
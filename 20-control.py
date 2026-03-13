# Inicializar contadores y acumulador
total_recaudado = 0
basico = 0
premium = 0
familiar = 0


n = int(input("¿Cuántas personas desea registrar? "))

for i in range(n):
    print(f"\n--- Persona {i+1} ---")
    nombre = input("Ingrese el nombre: ")
    edad = int(input("Ingrese la edad: "))
    plan = input("Tipo de plan (basico/premium/familiar): ").lower()
    
    
    if plan == "basico":
        valor = 50000
        basico += 1
    elif plan == "premium":
        valor = 90000
        premium += 1
    elif plan == "familiar":
        valor = 130000
        familiar += 1
    else:
        print("Plan no válido, se registrará 0")
        valor = 0
    
    total_recaudado += valor
    
    
    if edad < 18:
        print("Registro juvenil")
    elif edad >= 60:
        print("Beneficio senior")
    
    print(f"{nombre} registrado. Plan: {plan} - Valor: {valor}")


max_plan = max(basico, premium, familiar)
if max_plan == basico:
    plan_mas_vendido = "basico"
elif max_plan == premium:
    plan_mas_vendido = "premium"
else:
    plan_mas_vendido = "familiar"

print("\n--- RESULTADOS DEL CLUB ---")
print(f"Total recaudado: {total_recaudado}")
print(f"Personas con plan básico: {basico}")
print(f"Personas con plan premium: {premium}")
print(f"Personas con plan familiar: {familiar}")
print(f"Plan más vendido: {plan_mas_vendido}")
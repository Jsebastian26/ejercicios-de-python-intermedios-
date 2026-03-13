# pide la hora de llegada 

print("BIENVENIDO A LA PELUQERIA:")

llegada=int(input("ingresa la hora de llegada:"))

if  6<= llegada <=11:
    print("si llega entre 6 y 11 tu turno es de mañana")

elif 12<= llegada <=17:
    print("tu turno es de tarde ")

elif 18<= llegada <=22:
    print("turno de noche")

else:
    print("fuera de rango del horario")
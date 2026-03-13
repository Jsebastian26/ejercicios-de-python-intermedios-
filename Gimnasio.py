edad=int(input("porfavor ingrese su edad"))

if edad<=13:
    print("no puedes ingresa ves a dormir")
    
elif 13 <= edad <= 17:
    print("pertenece a la clase juvenil")

elif 18 <= edad <=59:
    print("pertenece a la clase general")

else: print("pertenece a la clase sensorial")
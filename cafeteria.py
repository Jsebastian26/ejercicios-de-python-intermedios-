#pide al usuario la bebida 
#unidades que desea comprar

cafe=4000
te=3500
jugo=5000

print("bebidas")
print("1.cafe",cafe)
print("2.te",te)
print("3.jugo",jugo)

compra=int(input("que bebida quieres (1/2/3):"))

unidad=int(input("cuantas bebidas quieres?:"))

if compra==1:
    total= cafe * unidad
    print("compraste",unidad,"cafe total a pagar:",total)

elif compra ==2:
    total= te*unidad
    print("compraste",unidad,"te total a pagar:",total)
    

elif compra==3:
    total=jugo*unidad
    print("compraste",unidad,"jugo total a pagar:",total)
    
else:
    print("opcion no valida ")



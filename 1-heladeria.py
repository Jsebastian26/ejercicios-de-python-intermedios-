vainilla=0
chocolate=0
fresa=0

print ("registro de pedidos de la heladeria ")

for i in range (5):
    print(f"\npedido numero {i+1}")
    
    opcion=input("elija un sabor:(vainilla / chocolate / fresa):").lower()
    
    
    if opcion == "vainilla":
        vainilla =+1
        
    elif opcion == "chocolate":
        chocolate =+1
    
    elif opcion == "fresa":
        fresa =+1
        
    else:
        print("sabor no valido este pedido no contara ")
        
        
        print ("\n--resultado de las ventas---")
        print(f"vainilla: {vainilla} vaces")
        print(f"vainilla: {chocolate} vaces")
        print(f"vainilla: {fresa} vaces")
                
#muestra el total a pagar 

horas=int(input("cuantas horas fueron"))

horas_normales=5000
horas_extras= horas-1

if horas_extras>0:
    horas_normales = horas_normales+(horas_extras*3000)
    
print(f"total a pagar:${horas_normales}")

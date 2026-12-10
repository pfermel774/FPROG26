#------------------------------------------
#   Autor:      Pablo Fernandez
#   Fecha:      26 / 11 / 2026
#   Funcion:    Avisar sobre la capacidad de los switch
#------------------------------------------
CAPACIDAD=8
CAPACIDAD1=16
CAPACIDAD2=24
CAPACIDAD3=48
tamaño=int(input("Puertos del switch(8 , 16 , 24 , 48): "))
ocupados=int(input("Puertos ocupados: "))
disponible=tamaño-ocupados

if tamaño == 8 or tamaño == 16 or tamaño == 24 or tamaño == 48:
    print("Quedan ",disponible,"puertos libres")
    if disponible == 0:
        print("Falta otro switch")
    elif disponible <=2:
        print("Aviso: el switch está casi lleno")
    else:
        print("Queda espacio suficiente")       
else:
    print("No hay switches de ese tamaño")

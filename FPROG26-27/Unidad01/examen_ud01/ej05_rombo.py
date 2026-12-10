#Programa para formar una figura, hecha por Pablo el 29/10/2026
caracter = input ("Caracter: ")
cantidad = input ("Tamaño del bloque: ")
escalon_uno =  caracter * int(cantidad)
escalon_dos = caracter * (int(cantidad) *3 )
escalon_tres = caracter * (int(cantidad) * 5 )

print ("   ", escalon_uno,"\n"," ",escalon_dos,"\n",escalon_tres,"  ",escalon_dos,"\n","    ", escalon_uno)
#Escalera de caracteres, hecha por Pablo el 22/10/2026
caracter = input("Que caracter usaras:")
ancho = input("Que ancho tendra:")
peldaño1 = caracter * int(ancho)
peldaño2 = caracter * (int(ancho)*2)
peldaño3 = caracter * (int(ancho)*3)
peldaño4 = caracter * (int(ancho)*4)

print(peldaño1, peldaño2, peldaño3, peldaño4, sep="\n")
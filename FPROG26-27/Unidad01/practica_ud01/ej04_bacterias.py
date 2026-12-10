#Calculadora de bacterias, hecha por Pablo el 22/10/2026
Inicial = input("¿Que poblacióm hay?:")
Nacimiento = input("¿Cuantas nacieron?:")
Muertes = input("¿Cuantas murieron?:")
Poblacion = int(Inicial)
print("Poblacion inicial:", Inicial)
print("Bacterias que nacen:", Nacimiento)
print("Bacterias que mueren:", Muertes)
Poblacion += int(Nacimiento)
print("Tras los nacimietos:", Poblacion)
Poblacion -= int(Muertes)
print("Tras las muertes:", Poblacion)
Poblacion *= 2
print("Tras la noche:", Poblacion)
Poblacion /= 4
print("En cada placa:", Poblacion)
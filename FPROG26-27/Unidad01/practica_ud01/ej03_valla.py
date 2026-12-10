#Calculadora de perimetro para una valla, hecha por Pablo el 22/10/2026
Largo = input("¿Cuanto largo quieres?:")
Ancho = input("¿Y cuanto ancho necesitas?:")
Precio_Metro = 8.50
Necesidad = (float(Largo) * 2) + (float(Ancho) * 2)
Precio = float(Necesidad) * float(Precio_Metro)

print("Largo del jardín (m):", float(Largo))
print("Ancho del jardín (m):", float(Ancho))
print("Metros de valla:", float(Necesidad))
print("Coste de la valla:", float(Precio),"€")
capacidad_total = int(input("Capacidad del disco: "))
espacio_ocupado = int(input("Espacio ocupado: "))
espacio_porcentual = (espacio_ocupado * 100) / capacidad_total
print("Disco ocupado: ", espacio_porcentual, "%")
if espacio_ocupado > capacidad_total * 0.9:
    print("¡AVISO! ¡El disco está casi lleno!")
else:
    print("Espacio suficiente")
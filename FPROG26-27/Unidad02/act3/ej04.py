LONGITUD_MINIMA = 8
LONGITUD_FUERTE = 12

usuario = input("Usuario: ")
clave = input("Nueva contraseña: ")

if len(clave) < LONGITUD_MINIMA:
    print(f"Error: debe tener al menos {LONGITUD_MINIMA} caracteres")
elif " " in clave:
    print("Error: no puede contener espacios")
elif clave.isdigit():
    print("Error: no puede estar formada solo por números")
elif clave.isalpha():
    print("Error: no puede estar formada solo por letras")
elif clave == clave.lower():
    print("Error: debe tener al menos una letra mayúscula")
elif usuario.lower() in clave.lower():
    print("Error: no puede contener el nombre de usuario")
else:
    print("Contraseña válida")
    if len(clave) >= LONGITUD_FUERTE:
        print("Nivel: fuerte")
    else:
        print("Nivel: aceptable")
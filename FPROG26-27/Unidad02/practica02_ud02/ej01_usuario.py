nombre=input("Nombre de usuario: ")
nombre.strip
longitud= len(nombre)
mayuscula= nombre.isupper()
numeros= nombre.isdigit()
letras= nombre.isalpha()
minuscula= nombre.islower()
if longitud <4:
    print("Nombre de usuario invalido: usa de 4 a 12 letras en minuscula")
elif longitud >12:
    print("Nombre de usuario no válido: usa de 4 a 12 letras en minuscula")
elif mayuscula == True or numeros is True:
    print("Nombre de usuario invalido: usa de 4 a 12 letras en minuscula")
else:
    if letras is True and minuscula == True:
        print("Nombre de usuario valido: ",nombre)
    else:
        print("Nombre de usuario invalido: usa de 4 a 12 letras en minuscula")
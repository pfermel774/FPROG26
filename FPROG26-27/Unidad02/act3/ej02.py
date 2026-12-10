archivo=input("Nombre del fichero: ")
if archivo.endswith(".py"):
    print("Es un script de python")
elif archivo.endswith(".png"):
    print("Es una imagen")
elif archivo.endswith(".jpg"):
    print("Es una imagen")
elif archivo.endswith(".pdf"):
    print("Es un documento")
elif archivo.endswith(".docx"):
    print("Es un documento")
elif "." in archivo:
    print("Tipo de extension desconocido")
else:
    print("El fichero no tiene extension")

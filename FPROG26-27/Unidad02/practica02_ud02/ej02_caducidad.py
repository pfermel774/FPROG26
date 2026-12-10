CADUCIDAD=90
dias=int(input("Dias desde el ultimo cambio: "))
print("Dias desde el ultimo cambio: ",dias)
robadas=input("¿Aparece en una lista de contraseñas robadas? (s/n): ")
if dias > 90:
    print("Cambia la contraseña ya")
elif robadas == "s":
    print("Cambia la contraseña ya")
elif robadas == "n" and dias < CADUCIDAD:
    dias=CADUCIDAD-dias
    print("Contraseña valida. Días para que caduque: ",dias)
else:
    print("No valido, Responde solo dias y con s o n")
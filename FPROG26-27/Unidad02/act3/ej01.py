USUARIO="admin"
CONTRASEÑA="Fprog2627"

usu_acceso=input("Usuario: ")
cont_acceso=input("Contraseña: ")
if usu_acceso.lower() == USUARIO and cont_acceso.capitalize() == CONTRASEÑA:
    print("Acceso concedido")
else:
    print("Usuario o contraseña incorrecto")
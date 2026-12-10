roles= "invitado" , "alumno" , "profesor" , "administrador"
acciones="ver" , "editar" , "borrar" , "instalar"
ver= "invitado" , "alumno", "profesor" , "administrador"
editar= "alumno" , "profesor" , "administrador"
borrar= "profesor" , "administrador"
instalar= "administrador"

rol=str(input("Rol (invitado, alumno, profesor o administrador): "))
accion=str(input("Acción (ver, editar, borrar o instalar): "))

if rol not in roles:
    print("Error: rol no valido")
else:
    if accion not in acciones:
        print("Error: acción no valida")
    else:
        if accion is ver and rol in ver:
            print("Todos tienen permisos de ver")
        elif accion is editar and rol in editar:
            print("Permitido: tienes permisos de edición")
        elif accion is borrar and rol in borrar:
            print("Permitido: tienes permiso de borrado")
        elif accion is instalar and rol in instalar:
            print("Permitido: tienes permiso de instalacion")
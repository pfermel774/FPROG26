#------------------------------------------
#   Autor:      Pablo Fernandez
#   Fecha:      26 / 11 / 2026
#   Funcion:    Confirmar la MAC correcta
#------------------------------------------
LONGITUD_MINIMA=17
SEPARADORES=5
mac=input("Dirección MAC: ").strip
print(mac)
if len(mac) < LONGITUD_MINIMA:
    print 
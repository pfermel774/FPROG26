precio=int(input("Precio del producto: "))
cantidad=int(input("Unidades totales: "))
cod_post=(input("Codigo postal: "))
if precio <= 0 or cantidad <=1 >=5:
    print("Error: precio o unidades no válidos (máximo 5 unidades)")
else:
    subtotal=precio * cantidad
    if cod_post.startswith("38") or cod_post.startswith("35"):
        total=subtotal+15
        print("Subtotal: ",subtotal, "-", "Envio: 15€", "-", "Total: ",total )
        
ENVIO_GRATIS = 50
ENVIO = 5
coste = int(input("Importe total del pedido: "))
premium = input("¿Es cliente premium? (s/n): ")
premium=premium.lower()
error= coste <= 0
if error == False:
    if coste >= ENVIO_GRATIS:
        print("Envío gratis. Total: ",coste,"€")
    elif coste < ENVIO_GRATIS:
        if premium == "s":
            print("Envío gratis. Total: ",coste,"€")
        elif premium == "n":
            coste_envio=coste+ENVIO
            print("Gastos de envío 5€. Total:", coste_envio)
else:
    print("Error, datos invalidos")
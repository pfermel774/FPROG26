metodo_pago=input("Forma de pago (tarjeta, bizum, transferencia o contrarrembolso): ")
metodo_pago=metodo_pago.lower()
match metodo_pago:
    case "tarjeta":
        print("Pago inmediato: el pedido sale hoy")
        caducidad=input("¿La tarjeta caduca este mes?: ")
        if caducidad == "s":
            print("Aviso: actualiza la tarjeta en tu perfil")
        elif caducidad == "n":
            print("Tarjeta correcta") 
        else:
            print("Error, pruebe otra vez")   

    case "bizum":
        print("Pago inmediato: el pedido sale hoy")

    case "transferencia":
        print("El pedido sale cuando llegue el dinero (1 o 2 días)")

    case "contrarrembolso" | "contrarembolso":
        print("Recargo de 3€: pagas al recibir el pedido")

    case _ :
        print("Datos invalidos o forma de pago no válida")   
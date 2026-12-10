pedido=int(input("Unidades en el pedido: "))
almacen=int(input("Unidades en el almacén: "))
pago=input("¿Pago realizado?(s/n): ")
pago=pago.lower()
error_pedido=pedido <= 0
error_almacen=almacen < 0
if error_pedido == False and error_almacen == False:
    if pedido >= almacen and pago == "s":
        print("Pedido listo para enviar")
    elif pedido < almacen:
        falta=almacen - pedido
        print("Faltan ",falta," unidades en el almacen")
    elif pago == "n":
        print("Pedido parado: esperando el pago")
else:
    print("Error, datos invalidos")
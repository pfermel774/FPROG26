Precio_Solo = float(input("Precio producto:"))
IVA = int(input("IVA total:"))
Precio_IVA = (Precio_Solo * IVA) / 100
print("Precio del producto sin IVA:" + " " + str(Precio_Solo))
print("Porcentaje de IVA (%):" + " " + str(IVA))
print("Base imponible:" + " " + str(Precio_Solo))
print("IVA (" + str(IVA) + "%):" + " " +str(Precio_IVA))
print("Total a pagar:" + " " + str(Precio_Solo + Precio_IVA))
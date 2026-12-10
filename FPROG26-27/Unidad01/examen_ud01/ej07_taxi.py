#Calculo de ticket de taxi, hecho por Pablo el 29/10/2026
BAJADA_BANDERA = 3.5
KILOMETROS = 1.2
MALETA = 0.5
recorrido = input ("Kilometros recorridos: ")
empacaje = input ("Maletas: ")
personas = input("Personas que compartes el taxi: ")
print ("="*25)
print ("RECIBO DEL TAXI")
print ("="*25)
print ("Kilómetros:",recorrido,sep="\t\t", end="€\n")
maleta_precio = MALETA * int(empacaje)
print ("Maletas: ",maleta_precio,sep="\t\t", end="€\n")
print ("Bajada bandera: ",BAJADA_BANDERA,sep="\t", end="€\n")
precio_reccorido = float(recorrido) * KILOMETROS
print ("Coste kilometro: ",precio_reccorido,sep="\t", end="€\n")
precio_maletas = MALETA * int(empacaje)
print ("Coste maletas: ",precio_maletas,sep="\t\t", end="€\n")
print ("-"*25)
total = precio_maletas + precio_reccorido + BAJADA_BANDERA
print ("TOTAL: ",total,sep="\t\t\t", end="€\n")
total /= int(personas)
print ("Cada persona: ",total,sep="\t\t", end="€")
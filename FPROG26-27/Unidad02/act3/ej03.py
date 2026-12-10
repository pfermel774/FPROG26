AÑOS_GARANTIA = 3
CAUSAS_NO_CUBIERTAS = ("AGUA")
CAUSAS_NO_CUBIERTAS2 = ("GOLPE")

años = int(input("Años del equipo: "))
causa = input("Causa de la avería: ").strip().upper()

if CAUSAS_NO_CUBIERTAS in causa:
    print("Reparación no cubierta: hay que hacer un presupuesto al cliente")
elif CAUSAS_NO_CUBIERTAS2 in causa:
    print("Reparación no cubierta: hay que hacer un presupuesto al cliente")
elif años > AÑOS_GARANTIA:
    print("Reparación no cubierta: hay que hacer un presupuesto al cliente")
else:
    print("Reparación cubierta por la garantía")

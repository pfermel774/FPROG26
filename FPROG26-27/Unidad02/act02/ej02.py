MANO_OBRA=25
DESPLAZAMIENTO=30
IVA=21
HORA_MINIMA=1

horas_trabajadas=float(input("Horas de trabajo: "))
contrato=str(input("Tiene contrato de mantenimiento (s/n): "))
horas_facturadas = max(HORA_MINIMA , horas_trabajadas)
print
coste = MANO_OBRA * horas_facturadas
print("Mano de obra: ",coste,"€")
if contrato == "s":
    print("Desplazamiento: 0")
    viaje = 0
else:
    print("Desplazamiento:", DESPLAZAMIENTO)
    viaje = 30

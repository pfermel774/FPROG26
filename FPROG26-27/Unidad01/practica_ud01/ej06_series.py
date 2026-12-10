#Calculadora de precio mensual, hecha por Pablo el 22/10/2026
PRECIO_MES = 12
CUOTA_EXTRA = 3
cuentas = input("¿Cuantas cuentas extras necesitas?:")
personas = input("¿Cuantas personas sois?:")

print("Perfiles extra:",cuentas, sep="\t")
print("Personas que comparten la cuenta:",personas,sep="\t")
print("="*25)
print("RECIBO DE LA PLATAFORMA")
print("="*25)
print("Perfiles extra:",int(cuentas),sep="\t")
perfiles_total = int(cuentas) + 1
print("Perfiles total:",perfiles_total,sep="\t")
print("Cuota mensual:",PRECIO_MES,sep="\t")
precio_perfiles = int(cuentas) * int(CUOTA_EXTRA)
print("Coste perfiles:",precio_perfiles,sep="\t")
print("-"*25)
total = PRECIO_MES + perfiles_total
print("TOTAL:",total,sep="\t\t")
total_por_persona = total / int(personas)
print("Cada persona:",total_por_persona,sep="\t")
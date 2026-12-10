#Te dice la fecha en diferentes formatos, hecha por Pablo el 22/20/2026
DIA = input("¿Que dia es hoy?:")
MES = input("¿En que mes estamos?:")
AÑO = input("¿En que año?:")

print("Español: (",end="")
print(DIA,MES,AÑO, sep="/", end=")")
print()
print("ISO: (",end="")
print(AÑO,MES,DIA, sep="-", end=")")
print()
print("Largo: (",end="")
print(DIA,MES,AÑO, sep=" del ", end=")")
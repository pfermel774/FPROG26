Segundos = int(input("Introduce una cantidad de segundos: "))
Horas = Segundos // 3600
Segundos_de_Horas = Segundos % 3600
Minutos = Segundos_de_Horas // 60
Segundos_de_Minutos = Segundos_de_Horas % 60
print(Segundos, "segundos son:", Horas, "h", Minutos, "min", Segundos_de_Minutos, "s")
print("Formato reloj:", str(Horas),":",str(Minutos),":",str(Segundos_de_Minutos))
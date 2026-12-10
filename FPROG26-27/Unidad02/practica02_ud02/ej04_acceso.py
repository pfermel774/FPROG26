DIAS_NORMALES: "lunes" "martes" "miercoles" "jueves" "viernes"
DIAS_RAROS: "sabado" "domingo"
HORAS_TRABAJO: 
dia=input("Dia de la semana: ")
hora=input("Hora (0-23): ")
int_f=input("Intentos fallidos antes de entrar: ")
if dia in DIAS_RAROS and int_f >=3 and hora >=15:
    print("ALERTA: posible ataque, bloquea la cuenta")
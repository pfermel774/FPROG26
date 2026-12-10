#Programa para calcular el barniz de un terreno, hecho por Pablo el 29/10/2026
VALOR_PI = 3.1416
radio = float(input("Que radio tiene (m): "))
superficie = VALOR_PI * (radio * radio)
print ("Superficie a barnizar: ",superficie," m2")
ribete = 2 * VALOR_PI * radio
print ("Ribete del borde: ", ribete, "m")
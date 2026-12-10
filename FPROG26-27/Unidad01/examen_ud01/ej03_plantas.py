#Programa para calcular plantas por invernadero tras sucesos, hecho por Pablo el 29/10/2026
plant_ini = int(input ("Plantas iniciales: "))
plant_comp = int(input ("Plantas compradas: "))
plant_sec = int(input ("Plantas que se secan: "))
plantas = plant_ini
plantas +=plant_comp
print ("Tras la compra: ", plantas)
plantas -=plant_sec
print ("Tras las bajas: ", plantas)
plantas *= 3
print ("Tras los esquejes: ", plantas)
plantas //= 5
print ("En cada invernadero: ", plantas)
Examen1 = 6.5
Examen2 = 4.0
Proyecto = 7.2

Nota_Teoria = (Examen1 + Examen2) / 2
print("Media de teoría:", Nota_Teoria)
Nota_Final = (Nota_Teoria * 0.4) + (Proyecto * 0.6)
print("Nota final:", Nota_Final)
print("¿Aprobado?:", Nota_Final>5)

#Cambia debido al orden de las operaciones que hace Python con los operadores
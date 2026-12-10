Cafe = 1.35
Tostada = 2.10
Zumo = 2.80

Cafe *= 3
Tostada *= 4
Zumo *= 1

Precio_Final = Cafe + Tostada + Zumo

print( "Total:", Precio_Final) 

Precio_Grupal = Precio_Final / 4

print( "Cada uno paga:", Precio_Grupal )

Precio_Final += Precio_Final*0.10

print( "Total con propina:", Precio_Final)

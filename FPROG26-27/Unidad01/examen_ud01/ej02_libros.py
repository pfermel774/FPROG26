#Programa para calcular libros por estanterias, hecho por Pablo el 29/10/2026
LIBRO_POR_ESTANTE = 30
ESTANTERIAS = 5
LIBRO_POR_ESTANTERIA = 150
libros = input ("Libros a colocar: ")
estanterias_llenas = int(libros) // (LIBRO_POR_ESTANTE * ESTANTERIAS)
print ("ESTANTERIAS completas: ",estanterias_llenas)
estantes_completos = ((int(libros) - (estanterias_llenas * LIBRO_POR_ESTANTERIA)) // LIBRO_POR_ESTANTE)
print ("Estantes llenos en la ultima ",estantes_completos)
libros_sueltos = int(libros) - ((estanterias_llenas * LIBRO_POR_ESTANTERIA) + (estantes_completos * LIBRO_POR_ESTANTE))
print ("Libros sueltos: ",libros_sueltos)
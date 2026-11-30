"""
listas (arrays) colecciones o conjuntos de datos o valores
bajo un unico nombre .
para accder a esos valores podemos usar un indice numerico


# definir la lista
peliculas = ["batman", "spiderman", "El señor de los anillos"]
print(peliculas)

cantantes = list(('maelo', 'marck', 'jennifer lopez'))
print(cantantes)

years = list(range(2024, 2050))
print(years)

variada = ["victor", 30, 4.4, True, "texto"]
print(variada)

#indices
peliculas = ["batman", "spiderman", "El señor de los anillos"]
peliculas[1]= "la gran estafa"
print(peliculas[1])
print(peliculas[-2])
print(peliculas[1:3])
print(peliculas[0:2])
print(peliculas[0:])

# añadir elementos a una lista
peliculas.append("el hobbit")
print(peliculas)

#recorrer una lista


nueva_pelicula =""
while nueva_pelicula != "parar":
    nueva_pelicula = input(" introduce la nueva pelicula: ")

    if nueva_pelicula !="parar":
        peliculas.append(nueva_pelicula)

print("**********listado de peliculas***********")

for pelicula in peliculas:
    print(f"{peliculas.index(pelicula)+1} {pelicula}")
"""

# listas multidimensionales

print("\n**************listado de contactos************************")
contactos = [
    [
        'carlos',
        'carlos@gmail.com'
    ],
    [
        'luis',
        'luis@gmail.com'
    ],
    [
        'sandra',
        'sandra@gmail.com'
    ]
]
for contacto in contactos:
    for elemento in contacto:
        if contacto.index(elemento) == 0:
          print("nombre: " + elemento)
        else:
           print("email:" + elemento)
    print("\n")







#print(contactos[1][1])

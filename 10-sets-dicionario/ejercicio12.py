# Ejercicio con conjuntos en Python: Solicitar al usuario que ingrese los nombres de pila de los alumnos de nivel primario, finalizando al ingresar "x". A continuación, solicitar los nombres de alumnos de nivel secundario, finalizando al ingresar "x". Informar los nombres de todos los alumnos de primaria y secundaria, sin repeticiones; informar qué nombres se repiten entre primaria y secundaria; e informar qué nombres de primaria no se repiten en secundaria.

def cargar_nombres(alumnos):
    nombre = input("Ingrese un nombre (x para terminar): ")

    while nombre.lower() != "x":
        alumnos.add(nombre)
        nombre = input("Ingrese un nombre (x para terminar): ")

    return alumnos


primaria = set()
secundaria = set()

print("ALUMNOS DE PRIMARIA")
primaria = cargar_nombres(primaria)

print("ALUMNOS DE SECUNDARIA")
secundaria = cargar_nombres(secundaria)

print("\nNOMBRES DE TODOS LOS ALUMNOS:")
for nombre in primaria | secundaria:
    print(nombre)

print("\nNOMBRES COMUNES:")
for nombre in primaria & secundaria:
    print(nombre)

print("\nNOMBRES DE PRIMARIA QUE NO SE REPITEN EN SECUNDARIA:")
for nombre in primaria - secundaria:
    print(nombre)

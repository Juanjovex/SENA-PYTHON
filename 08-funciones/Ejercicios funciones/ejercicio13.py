# 13. Programa para obtener un identificador para cada socio de un club.
# Se ingresa nombre completo y DNI de cada socio, termina cuando se ingresa
# un nombre vacio. El DNI debe tener 7 u 8 digitos, si no, se vuelve a pedir.
# El identificador es: el primer nombre, la cantidad de letras del apellido
# y los primeros 3 digitos del DNI.
# Ejemplo: Alba Maria Linares, DNI 25834910 -> Alba7258

def validar_dni(dni):
    if dni.isdigit() and (len(dni) == 7 or len(dni) == 8):
        return True
    else:
        return False

def identificador(nombre, dni):
    partes = nombre.split()
    primer_nombre = partes[0]
    apellido = partes[-1]
    return primer_nombre + str(len(apellido)) + dni[0:3]

nombre = input("Nombre completo: ")
while nombre != "":
    dni = input("DNI: ")
    while not validar_dni(dni):
        print("DNI incorrecto, debe tener 7 u 8 digitos")
        dni = input("DNI: ")
    print("Identificador:", identificador(nombre, dni))
    nombre = input("Nombre completo: ")

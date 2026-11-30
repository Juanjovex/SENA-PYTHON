# 11. Escribir una funcion que, dado un numero de DNI, retorne True si el
# numero es valido y False si no lo es. Para que un numero de DNI sea valido
# debe tener entre 7 y 8 digitos.

def validar_dni(dni):
    if dni.isdigit() and (len(dni) == 7 or len(dni) == 8):
        return True
    else:
        return False

numero = input("Ingrese el numero de DNI: ")
print(validar_dni(numero))

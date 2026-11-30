# 1. Solicitar al usuario que ingrese su direccion email. Imprimir un mensaje
# indicando si la direccion es valida o no, valiendose de una funcion para
# decidirlo. Una direccion se considerara valida si contiene el simbolo "@".

def validar_email(email):
    if "@" in email:
        return True
    else:
        return False

correo = input("Ingrese su email: ")
if validar_email(correo):
    print("La direccion es valida")
else:
    print("La direccion no es valida")

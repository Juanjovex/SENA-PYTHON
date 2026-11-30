# 5. Solicitar al usuario un numero entero y luego un digito. Informar la
# cantidad de ocurrencias del digito en el numero, utilizando para ello una
# funcion que calcule la frecuencia.

def frecuencia(numero, digito):
    cont = 0
    while numero > 0:
        if numero % 10 == digito:
            cont = cont + 1
        numero = numero // 10
    return cont

num = int(input("Ingrese un numero entero: "))
dig = int(input("Ingrese un digito: "))
print("El digito", dig, "aparece", frecuencia(num, dig), "veces")

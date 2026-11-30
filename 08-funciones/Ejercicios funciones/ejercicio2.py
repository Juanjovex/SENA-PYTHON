# 2. Solicitar numeros al usuario hasta que ingrese el cero. Por cada uno,
# mostrar la suma de sus digitos (utilizando una funcion que realice dicha suma).

def suma_digitos(numero):
    suma = 0
    while numero > 0:
        suma = suma + numero % 10
        numero = numero // 10
    return suma

num = int(input("Ingrese un numero (0 para terminar): "))
while num != 0:
    print("La suma de sus digitos es:", suma_digitos(num))
    num = int(input("Ingrese un numero (0 para terminar): "))

# 3. Solicitar numeros al usuario hasta que ingrese el cero. Por cada uno,
# mostrar la suma de sus digitos. Al finalizar, mostrar la sumatoria de todos
# los numeros ingresados y la suma de sus digitos. Reutilizar la misma funcion
# realizada en el ejercicio 2.

def suma_digitos(numero):
    suma = 0
    while numero > 0:
        suma = suma + numero % 10
        numero = numero // 10
    return suma

total = 0
num = int(input("Ingrese un numero (0 para terminar): "))
while num != 0:
    print("La suma de sus digitos es:", suma_digitos(num))
    total = total + num
    num = int(input("Ingrese un numero (0 para terminar): "))

print("La sumatoria de todos los numeros es:", total)
print("La suma de los digitos de la sumatoria es:", suma_digitos(total))

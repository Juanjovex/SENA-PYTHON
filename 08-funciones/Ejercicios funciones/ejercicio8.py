# 8. Solicitar al usuario el ingreso de numeros primos. La lectura finalizara
# cuando ingrese un numero que no sea primo. Por cada numero, mostrar la suma
# de sus digitos. Tambien solicitar al usuario un digito e informar la cantidad
# de veces que aparece en el numero (frecuencia). Al finalizar el programa,
# mostrar la factorial del mayor numero ingresado.

def es_primo(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

def suma_digitos(numero):
    suma = 0
    while numero > 0:
        suma = suma + numero % 10
        numero = numero // 10
    return suma

def frecuencia(numero, digito):
    cont = 0
    while numero > 0:
        if numero % 10 == digito:
            cont = cont + 1
        numero = numero // 10
    return cont

def factorial(n):
    resultado = 1
    for i in range(1, n + 1):
        resultado = resultado * i
    return resultado

mayor = 0
num = int(input("Ingrese un numero primo: "))
while es_primo(num):
    print("La suma de sus digitos es:", suma_digitos(num))
    dig = int(input("Ingrese un digito: "))
    print("El digito", dig, "aparece", frecuencia(num, dig), "veces")
    if num > mayor:
        mayor = num
    num = int(input("Ingrese un numero primo: "))

print(num, "no es primo")
if mayor > 0:
    print("El factorial del mayor numero ingresado es:", factorial(mayor))

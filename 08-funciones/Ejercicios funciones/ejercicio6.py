# 6. Escribir un programa que pida numeros al usuario, mostrar el factorial de
# cada uno y, al finalizar, la cantidad total de numeros leidos en total.
# Utilizar una o mas funciones, segun sea necesario.

def factorial(n):
    resultado = 1
    for i in range(1, n + 1):
        resultado = resultado * i
    return resultado

cantidad = 0
num = int(input("Ingrese un numero (negativo para terminar): "))
while num >= 0:
    print("El factorial de", num, "es", factorial(num))
    cantidad = cantidad + 1
    num = int(input("Ingrese un numero (negativo para terminar): "))

print("Cantidad de numeros leidos:", cantidad)

# 7. Escribir un programa que pida numeros positivos al usuario. Mostrar el
# numero cuya sumatoria de digitos fue mayor y la cantidad de numeros cuya
# sumatoria de digitos fue menor que 10. Utilizar una o mas funciones, segun
# sea necesario.

def suma_digitos(numero):
    suma = 0
    while numero > 0:
        suma = suma + numero % 10
        numero = numero // 10
    return suma

mayor_suma = 0
numero_mayor = 0
menores = 0

num = int(input("Ingrese un numero positivo (0 para terminar): "))
while num > 0:
    s = suma_digitos(num)
    if s > mayor_suma:
        mayor_suma = s
        numero_mayor = num
    if s < 10:
        menores = menores + 1
    num = int(input("Ingrese un numero positivo (0 para terminar): "))

print("El numero con mayor suma de digitos es:", numero_mayor)
print("Cantidad de numeros con suma de digitos menor a 10:", menores)

# 3. Hacer un programa que tenga una lista de 8 números enteros y haga lo siguiente: recorrer la lista y mostrarla; hacer una función que recorra la lista de números y devuelva un string; ordenarla y mostrarla; mostrar su longitud; buscar algún elemento que el usuario pida por teclado.

numeros = []

for i in range(8):
    numero = int(input("Ingrese un número entero: "))
    numeros.append(numero)

print("Lista de números:")
for numero in numeros:
    print(numero)

def convertir_lista_a_string(lista):
    texto = ""
    for numero in lista:
        texto = texto + str(numero) + " "
    return texto

print("Lista en formato de texto:")
print(convertir_lista_a_string(numeros))

numeros.sort()
print("Lista ordenada:")
print(numeros)

print("Cantidad de números:", len(numeros))

buscar = int(input("¿Qué número desea buscar?: "))

if buscar in numeros:
    print("El número sí se encuentra en la lista.")
else:
    print("El número no se encuentra en la lista.")

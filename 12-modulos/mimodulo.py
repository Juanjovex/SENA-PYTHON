def holamundo(nombre):
  return f"Hola como estas,{nombre}"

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